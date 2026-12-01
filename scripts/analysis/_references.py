"""Conservative lexical extraction with physical source-line coordinates."""

from dataclasses import dataclass
import re

from _scanning import RPG_FIXED, rpg_format


WORD = r"&?[\w$#@*]+(?:-[\w$#@*]+)*"
TOKENS = re.compile(
    r"(?P<block>/\*.*?(?:\*/|\Z))|(?P<comment>//[^\r\n]*|--[^\r\n]*)"
    r"|(?P<literal>'(?:''|[^'\r\n])*'|\"(?:\"\"|[^\"\r\n])*\")"
    rf"|(?P<word>{WORD})|(?P<break>\n)|(?P<punct>[^\s])",
    re.S,
)
INCLUDE = re.compile(
    r"""^\s*/(?P<kind>copy|include)\b\s*(?P<value>'(?:''|[^'])*'|"(?:""|[^"])*"|[\w$#@.*-]+(?:/[\w$#@.*-]+)?(?:\s*,\s*[\w$#@.*-]+)?)""",
    re.I,
)
FIXED_OPERAND = re.compile(rf"""'(?:''|[^'])*'|{WORD}(?:/{WORD})?""")
DDS_KEYS = {"PFILE", "JFILE", "REF", "REFFLD"}
RPG_KEYWORDS = {"CALL", "CALLP", "EXTPGM", "EXTPROC", "EXEC", "SQL"}


@dataclass(frozen=True)
class Token:
    value: str
    kind: str
    line: int

    @property
    def upper(self):
        return self.value.upper()


def tokenize(lines, keep_breaks=False):
    line = 1
    for match in TOKENS.finditer("\n".join(lines)):
        value, kind = match.group(), match.lastgroup
        if kind not in {"block", "comment", "break"} or (keep_breaks and kind == "break"):
            yield Token(value, kind, line)
        elif keep_breaks and kind == "block" and "\n" in value:
            yield Token("\n", "break", line)
        line += value.count("\n")


def syntax(token, *options):
    return token.kind != "literal" and token.upper in options


def unquote(value):
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        quote = value[0]
        return value[1:-1].replace(quote * 2, quote)
    return value


def read_name(tokens, start):
    """Read a lexical operand, retaining dot or slash qualification."""
    if start >= len(tokens) or tokens[start].kind not in {"word", "literal"}:
        return "", start
    end = start + 1
    while (end + 1 < len(tokens) and syntax(tokens[end], ".", "/")
           and tokens[end + 1].kind in {"word", "literal"}):
        end += 2
    return "".join(token.value for token in tokens[start:end]), end


def operand_modality(value, bare="indeterminate"):
    if value.startswith(("'", '"')) and value[-1:] == value[:1]:
        return "static"
    if "&" in value or value.casefold() in {"*libl", "*curlib"}:
        return "dynamic"
    return bare


def add(output, line, ref_type, kind, value, modality, confidence="medium"):
    if value:
        output.append({"line": line, "type": ref_type, "target_kind": kind,
                       "value": value, "modality": modality, "confidence": confidence})


def split_parentheses(tokens, start):
    """Return the content of an outer group and the next token position."""
    if start >= len(tokens) or not syntax(tokens[start], "("):
        return [], start
    depth = 1
    for index in range(start + 1, len(tokens)):
        if syntax(tokens[index], "("):
            depth += 1
        elif syntax(tokens[index], ")"):
            depth -= 1
            if depth == 0:
                return tokens[start + 1:index], index + 1
    return [], len(tokens)


def group_at(tokens, start, key):
    index = start
    while index + 1 < len(tokens):
        if syntax(tokens[index], key) and syntax(tokens[index + 1], "("):
            return split_parentheses(tokens, index + 1)[0]
        if syntax(tokens[index], "("):
            # Nested keywords are handled by the command that owns the group.
            _, index = split_parentheses(tokens, index)
        else:
            index += 1
    return []


def rpg_rows(lines, output):
    marker = rpg_format(lines)["fully_free_marker"]
    host_lines = []
    sql_lines = []
    old_sql = False
    for number, line in enumerate(lines, 1):
        host = sql = line
        if not marker and re.match(r"^[ 0-9]{5}\s/(?:COPY|INCLUDE)\b", line, re.I):
            host = line[6:]
        is_fixed = not marker and RPG_FIXED.match(line)
        if not marker and line[6:7] == "*":
            host = sql = ""
        elif not marker and re.match(r"^[ 0-9]{5}C/EXEC\s+SQL\b", line, re.I):
            old_sql = True
            host, sql = "", line[7:]
        elif old_sql and re.match(r"^[ 0-9]{5}C/END-EXEC\b", line, re.I):
            old_sql = False
            host, sql = "", "END-EXEC"
        elif old_sql and re.match(r"^[ 0-9]{5}C\+", line, re.I):
            host, sql = "", line[7:80]
        elif is_fixed:
            spec = line[5].upper()
            host = line[6:80] if spec in {"D", "P"} else ""
            sql = ""
            if spec == "C":
                operation = line[25:35].strip().upper().split("(", 1)[0]
                if operation in {"CALL", "CALLP"}:
                    factor = line[35:49] if operation == "CALL" else line[35:80]
                    match = FIXED_OPERAND.match(factor.lstrip())
                    if match:
                        value = match.group()
                        kind = "program" if operation == "CALL" else "procedure"
                        bare = "static" if operation == "CALLP" else "indeterminate"
                        add(output, number, "rpg_" + operation.lower(), kind, unquote(value),
                            operand_modality(value, bare))
        include = INCLUDE.match(host)
        if include:
            value = unquote(include.group("value"))
            add(output, number, "rpg_" + include.group("kind").lower(), "include",
                re.sub(r"\s*,\s*", ",", value), "static", "high")
            host = sql = ""
        host_lines.append(host)
        sql_lines.append(sql)
    return host_lines, sql_lines


def rpg_references(lines, output):
    host, sql = rpg_rows(lines, output)
    tokens = list(tokenize(host, keep_breaks=True))
    for index, token in enumerate(tokens[:-1]):
        if token.kind != "word" or token.upper not in RPG_KEYWORDS or syntax(token, "EXEC", "SQL"):
            continue
        keyword = token.upper
        if keyword in {"CALL", "CALLP"}:
            previous = tokens[index - 1] if index else None
            if previous and previous.kind != "break" and not syntax(previous, ";"):
                continue
            start = index + 1
            if start < len(tokens) and syntax(tokens[start], "("):
                _, start = split_parentheses(tokens, start)
            value, _ = read_name(tokens, start)
            kind = "program" if keyword == "CALL" else "procedure"
            bare = "static" if keyword == "CALLP" else "indeterminate"
            add(output, token.line, "rpg_" + keyword.lower(), kind, unquote(value),
                operand_modality(value, bare))
        else:
            kind = "program" if keyword == "EXTPGM" else "procedure"
            group, end = split_parentheses(tokens, index + 1)
            if group:
                arguments = [entry for entry in group if entry.kind != "break"]
                value, _ = read_name(arguments, 0)
                if value.startswith("*") and len(arguments) > 2 and syntax(arguments[1], ":"):
                    value, _ = read_name(arguments, 2)
            else:
                value = keyword if end == index + 1 and syntax(tokens[index + 1], ";") else ""
            modality = operand_modality(value)
            add(output, token.line, "rpg_" + keyword.lower(), kind, unquote(value), modality)
    sql_references(sql, output, embedded=True)


def cl_commands(lines):
    segment = []
    for token in tokenize(lines, keep_breaks=True):
        if token.kind == "break":
            if segment and syntax(segment[-1], "+", "-"):
                segment.pop()
            elif segment:
                yield segment
                segment = []
        else:
            segment.append(token)
    if segment:
        yield segment


def cl_value(tokens, start, key):
    arguments = group_at(tokens, start, key)
    if arguments:
        return read_name(arguments, 0)[0]
    return read_name(tokens, start)[0]


def cl_call(tokens, index, output, ref_type):
    value = cl_value(tokens, index + 1, "PGM")
    add(output, tokens[index].line, ref_type, "program", unquote(value),
        operand_modality(value, "static"))


def cl_references(lines, output):
    for tokens in cl_commands(lines):
        for index, token in enumerate(tokens):
            if index and not syntax(tokens[index - 1], ":", "("):
                continue
            if syntax(token, "CALL"):
                cl_call(tokens, index, output, "cl_call")
            elif syntax(token, "OVRDBF"):
                alias = cl_value(tokens, index + 1, "FILE")
                destination = group_at(tokens, index + 1, "TOFILE")
                value = read_name(destination, 0)[0]
                add(output, token.line, "cl_override_alias", "file", unquote(alias),
                    "indeterminate", "low")
                add(output, token.line, "cl_override_target", "file", unquote(value),
                    operand_modality(value, "static"))
            elif syntax(token, "SBMJOB"):
                command = group_at(tokens, index + 1, "CMD")
                if command and syntax(command[0], "CALL"):
                    # Emit once here so the job boundary is explicit.
                    cl_call(command, 0, output, "cl_sbmjob_call")
                    break
                summary = "CMD" if command else "RQSDTA/default"
                add(output, token.line, "cl_sbmjob_command", "program", summary,
                    "indeterminate", "low")


def cobol_rows(lines):
    mode = None
    for line in lines:
        directive = re.search(r"^\s*(?:[0-9]{6}\s*)?>>SOURCE\s+(?:FORMAT\s+)?(?:IS\s+)?(FREE|FIXED)\b", line, re.I)
        if directive:
            mode = directive.group(1).upper()
            yield ""
            continue
        has_columns = re.match(r"^[ 0-9]{6}[ */dD-]", line)
        if mode != "FREE" and has_columns:
            yield "" if line[6] in "*/dD" else line[7:72]
        elif line.lstrip().startswith("*>"):
            yield ""
        else:
            yield line


def cobol_references(lines, output):
    code = [re.sub(r"""("(?:[^"]|"")*"|'(?:[^']|'')*')|\*>.*""",
                   lambda match: match.group(1) or "", row) for row in cobol_rows(lines)]
    tokens = list(tokenize(code))
    inside_sql = False
    for index, token in enumerate(tokens[:-1]):
        following = tokens[index + 1]
        if syntax(token, "EXEC") and syntax(following, "SQL"):
            inside_sql = True
        elif syntax(token, "END-EXEC"):
            inside_sql = False
        elif not inside_sql and syntax(token, "CALL", "COPY"):
            copying = token.upper == "COPY"
            value = following.value if following.kind in {"word", "literal"} else ""
            if copying and index + 3 < len(tokens) and syntax(tokens[index + 2], "IN", "OF"):
                library = tokens[index + 3]
                if library.kind in {"word", "literal"}:
                    value = f"{unquote(library.value)}/{unquote(value)}" if value else ""
            add(output, token.line, "cobol_" + token.upper.lower(),
                "include" if copying else "program", unquote(value),
                "static" if copying else operand_modality(value, "dynamic"))
    sql_references(code, output, embedded=True)


def dds_references(lines, output):
    code = [
        "" if line[6:7] == "*" or line.lstrip().startswith("//")
        else line[7:80] if re.match(r"^[ 0-9]{5}A", line, re.I) else line
        for line in lines
    ]
    tokens = list(tokenize(code))
    for index, token in enumerate(tokens[:-1]):
        key = token.upper
        if token.kind != "word" or key not in DDS_KEYS:
            continue
        arguments, _ = split_parentheses(tokens, index + 1)
        value, _ = read_name(arguments, 0)
        if key == "REFFLD":
            # The first operand is a field; operand two optionally supplies a file.
            _, end = read_name(arguments, 0)
            value, _ = read_name(arguments, end)
            if value.startswith("*"):
                value = ""
        if key == "JFILE":
            position = 0
            while position < len(arguments):
                value, end = read_name(arguments, position)
                add(output, token.line, "dds_jfile", "file", unquote(value),
                    operand_modality(value, "static"))
                position = end if end > position else position + 1
        else:
            add(output, token.line, "dds_" + key.lower(), "file", unquote(value),
                operand_modality(value, "static"))


def sql_statements(tokens, embedded):
    statement = []
    active = not embedded
    index = 0
    while index < len(tokens):
        token = tokens[index]
        if (embedded and syntax(token, "EXEC") and index + 1 < len(tokens)
                and syntax(tokens[index + 1], "SQL")):
            if statement:
                yield statement
            statement = []
            active = True
            index += 2
            continue
        if syntax(token, ";", "END-EXEC"):
            if statement:
                yield statement
            statement = []
            active = not embedded
        elif active:
            statement.append(token)
        index += 1
    if statement:
        yield statement


def cte_names(statement):
    names = set()
    beginning = 0
    if statement and syntax(statement[0], "DECLARE"):
        beginning = next((index + 1 for index, token in enumerate(statement[:-1])
                          if syntax(token, "FOR") and syntax(statement[index + 1], "WITH")), 0)
    if not statement or not syntax(statement[beginning], "WITH"):
        return names, 0
    index = beginning + 1
    if index < len(statement) and syntax(statement[index], "RECURSIVE"):
        index += 1
    while index < len(statement):
        alias, end = read_name(statement, index)
        if not alias:
            break
        if end < len(statement) and syntax(statement[end], "("):
            _, end = split_parentheses(statement, end)
        if end + 1 >= len(statement) or not syntax(statement[end], "AS"):
            break
        body, end = split_parentheses(statement, end + 1)
        if not body:
            break
        names.add(alias if alias.startswith('"') else alias.upper())
        if end >= len(statement) or not syntax(statement[end], ","):
            return names, end
        index = end + 1
    return names, 0


def sql_references(lines, output, embedded=False):
    for statement in sql_statements(list(tokenize(lines)), embedded):
        aliases, main_clause = cte_names(statement)
        first = statement[0].upper
        previous = ""
        for index, token in enumerate(statement):
            if token.kind != "word":
                previous = token.value
                continue
            key = token.upper
            database = (
                key in {"FROM", "JOIN", "REFERENCES"}
                or (key == "UPDATE" and index == main_clause)
                or (key == "INTO" and previous in {"INSERT", "MERGE"})
                or (key == "USING" and first == "MERGE")
                or (key == "TABLE" and previous in {"ALTER", "DROP", "TRUNCATE", "LOCK"})
            )
            if database or key == "CALL":
                value, end = read_name(statement, index + 1)
                comparable = value if value.startswith('"') else value.upper()
                if (value and comparable not in aliases and comparable not in {"TABLE", "FINAL", "OLD", "NEW", "ONLY"}
                        and not (end < len(statement) and syntax(statement[end], "(") and key in {"FROM", "JOIN"})):
                    dynamic = "*" in value or "&" in value
                    kind = "sql-procedure" if key == "CALL" else "database"
                    add(output, token.line, "sql_call" if key == "CALL" else "sql_relation",
                        kind, value, "dynamic" if dynamic else "static")
                elif key == "CALL" and index + 2 < len(statement) and syntax(statement[index + 1], ":"):
                    host, _ = read_name(statement, index + 2)
                    add(output, token.line, "sql_call", "sql-procedure", ":" + host, "dynamic")
            elif key in {"PREPARE", "EXECUTE"}:
                value, _ = read_name(statement, index + 1)
                add(output, token.line, "sql_dynamic", "database", value, "dynamic", "low")
            previous = key


def extract(language, lines):
    output = []
    if language in {"rpg", "sqlrpg"}:
        rpg_references(lines, output)
    elif language == "cl":
        cl_references(lines, output)
    elif language in {"cobol", "sqlcobol"}:
        cobol_references(lines, output)
    elif language == "dds":
        dds_references(lines, output)
    elif language == "sql":
        sql_references(lines, output)
    return output
