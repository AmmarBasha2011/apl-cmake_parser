"""مولّد تلقائياً — مكتبة cmake_parser لـ APL.

مكتبة cmake_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cmake_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CMAKE_PARSER_FUNCS = {
    "كماك_بارسير_است_است_ملف_نود": "cmake_parser.ast.AstFileNode",
    "كماك_بارسير_است_است_نود": "cmake_parser.ast.AstNode",
    "كماك_بارسير_است_بريك": "cmake_parser.ast.Break",
    "كماك_بارسير_است_بلوك": "cmake_parser.ast.Block",
    "كماك_بارسير_است_بويلتين": "cmake_parser.ast.Builtin",
    "كماك_بارسير_است_تضمين": "cmake_parser.ast.Include",
    "كماك_بارسير_است_خيار": "cmake_parser.ast.Option",
    "كماك_بارسير_است_ريتورن": "cmake_parser.ast.Return",
    "كماك_بارسير_است_ضبط": "cmake_parser.ast.Set",
    "كماك_بارسير_است_فور_يتش": "cmake_parser.ast.ForEach",
    "كماك_بارسير_است_فونكتيون": "cmake_parser.ast.Function",
    "كماك_بارسير_است_كوماند": "cmake_parser.ast.Command",
    "كماك_بارسير_است_كومينت": "cmake_parser.ast.Comment",
    "كماك_بارسير_است_كونتينوي": "cmake_parser.ast.Continue",
    "كماك_بارسير_است_ماث": "cmake_parser.ast.Math",
    "كماك_بارسير_است_ماكرو": "cmake_parser.ast.Macro",
    "كماك_بارسير_است_ونسيت": "cmake_parser.ast.Unset",
    "كماك_بارسير_است_وهيل": "cmake_parser.ast.While",
    "كماك_بارسير_است_يف": "cmake_parser.ast.If",
    "كماك_بارسير_بارسير_بارس_تري": "cmake_parser.parser.parse_tree",
    "كماك_بارسير_بارسير_بارس_راو": "cmake_parser.parser.parse_raw",
    "كماك_بارسير_خطأ_C_ماك_بارس_خطأ": "cmake_parser.error.CMakeParseError",
    "كماك_بارسير_خطأ_C_ماك_خطأ": "cmake_parser.error.CMakeError",
    "كماك_بارسير_خطأ_C_ماك_يكسبر_خطأ": "cmake_parser.error.CMakeExprError",
    "كماك_بارسير_ليكسير_توكين": "cmake_parser.lexer.Token",
    "كماك_بارسير_ليكسير_توكينيز": "cmake_parser.lexer.tokenize",
    "كماك_بارسير_ليكسير_سطر_رانجيس": "cmake_parser.lexer.line_ranges",
    "كماك_بارسير_ليكسير_نورماليز_لينيندينجس": "cmake_parser.lexer.normalize_lineendings",
    "كماك_بارسير_ينتيربريتير_ريسولف_ارجس": "cmake_parser.interpreter.resolve_args",
    "كماك_بارسير_ينتيربريتير_كونتيكست": "cmake_parser.interpreter.Context",
    "كماك_بارسير_ينتيربريتير_كونتيكست_يكسيستس": "cmake_parser.interpreter.Context.exists",
    "كماك_بارسير_ينتيربريتير_لوك_اهيد_مكرر": "cmake_parser.interpreter.LookAheadIterator",
    "كماك_بارسير_ينتيربريتير_لوك_اهيد_مكرر_اطّلع": "cmake_parser.interpreter.LookAheadIterator.peek",
    "كماك_بارسير_ينتيربريتير_يفال_يكسبر": "cmake_parser.interpreter.eval_expr",
}

CMAKE_PARSER_CONSTS = {
}

IMPORT_MODULES = ['cmake_parser', 'cmake_parser.ast', 'cmake_parser.error', 'cmake_parser.interpreter', 'cmake_parser.lexer', 'cmake_parser.parser']
IMPORT_CHECK = r"(?<![\w.])(?:cmake_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CMAKE_PARSER_HELP = [
    "# cmake_parser - مكتبة cmake_parser للغة APL",
]

_CMAKE_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cmake_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CMAKE_PARSER_CONSTS:
        return CMAKE_PARSER_CONSTS[word]
    if word in CMAKE_PARSER_FUNCS:
        return CMAKE_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CMAKE_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CMAKE_PARSER_TOKEN.sub(_cmake_parser_replace, text)
