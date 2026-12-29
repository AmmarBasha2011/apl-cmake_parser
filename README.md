Last updated: 2026-12-04

# مكتبة cmake_parser للغة APL

مكتبة cmake_parser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cmake_parser`.

## التثبيت

```
عمار مكتبة تحميل cmake_parser
```

أو من داخل مشروعك:

```apl
استورد cmake_parser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cmake_parser`، فلازم تكون متسطبة:

```
pip install cmake-parser
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 34، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كماك_بارسير_است_است_ملف_نود` | `cmake_parser.ast.AstFileNode` | دالة |
| `كماك_بارسير_است_است_نود` | `cmake_parser.ast.AstNode` | دالة |
| `كماك_بارسير_است_بريك` | `cmake_parser.ast.Break` | دالة |
| `كماك_بارسير_است_بلوك` | `cmake_parser.ast.Block` | دالة |
| `كماك_بارسير_است_بويلتين` | `cmake_parser.ast.Builtin` | دالة |
| `كماك_بارسير_است_تضمين` | `cmake_parser.ast.Include` | دالة |
| `كماك_بارسير_است_خيار` | `cmake_parser.ast.Option` | دالة |
| `كماك_بارسير_است_ريتورن` | `cmake_parser.ast.Return` | دالة |
| `كماك_بارسير_است_ضبط` | `cmake_parser.ast.Set` | دالة |
| `كماك_بارسير_است_فور_يتش` | `cmake_parser.ast.ForEach` | دالة |
| `كماك_بارسير_است_فونكتيون` | `cmake_parser.ast.Function` | دالة |
| `كماك_بارسير_است_كوماند` | `cmake_parser.ast.Command` | دالة |
| `كماك_بارسير_است_كومينت` | `cmake_parser.ast.Comment` | دالة |
| `كماك_بارسير_است_كونتينوي` | `cmake_parser.ast.Continue` | دالة |
| `كماك_بارسير_است_ماث` | `cmake_parser.ast.Math` | دالة |
| `كماك_بارسير_است_ماكرو` | `cmake_parser.ast.Macro` | دالة |
| `كماك_بارسير_است_ونسيت` | `cmake_parser.ast.Unset` | دالة |
| `كماك_بارسير_است_وهيل` | `cmake_parser.ast.While` | دالة |
| `كماك_بارسير_است_يف` | `cmake_parser.ast.If` | دالة |
| `كماك_بارسير_بارسير_بارس_تري` | `cmake_parser.parser.parse_tree` | دالة |
| `كماك_بارسير_بارسير_بارس_راو` | `cmake_parser.parser.parse_raw` | دالة |
| `كماك_بارسير_خطأ_C_ماك_بارس_خطأ` | `cmake_parser.error.CMakeParseError` | دالة |
| `كماك_بارسير_خطأ_C_ماك_خطأ` | `cmake_parser.error.CMakeError` | دالة |
| `كماك_بارسير_خطأ_C_ماك_يكسبر_خطأ` | `cmake_parser.error.CMakeExprError` | دالة |
| `كماك_بارسير_ليكسير_توكين` | `cmake_parser.lexer.Token` | دالة |
| `كماك_بارسير_ليكسير_توكينيز` | `cmake_parser.lexer.tokenize` | دالة |
| `كماك_بارسير_ليكسير_سطر_رانجيس` | `cmake_parser.lexer.line_ranges` | دالة |
| `كماك_بارسير_ليكسير_نورماليز_لينيندينجس` | `cmake_parser.lexer.normalize_lineendings` | دالة |
| `كماك_بارسير_ينتيربريتير_ريسولف_ارجس` | `cmake_parser.interpreter.resolve_args` | دالة |
| `كماك_بارسير_ينتيربريتير_كونتيكست` | `cmake_parser.interpreter.Context` | دالة |
| `كماك_بارسير_ينتيربريتير_كونتيكست_يكسيستس` | `cmake_parser.interpreter.Context.exists` | دالة |
| `كماك_بارسير_ينتيربريتير_لوك_اهيد_مكرر` | `cmake_parser.interpreter.LookAheadIterator` | دالة |
| `كماك_بارسير_ينتيربريتير_لوك_اهيد_مكرر_اطّلع` | `cmake_parser.interpreter.LookAheadIterator.peek` | دالة |
| `كماك_بارسير_ينتيربريتير_يفال_يكسبر` | `cmake_parser.interpreter.eval_expr` | دالة |
