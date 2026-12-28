"""Syntax styles and the scopes that use them.

STYLES maps a style to its dark color, its light color and its font style.
A color is a role or a palette step.
"""

STYLES = {
    # Plain code
    "comment": ("iron_400", "iron_600", "italic"),
    "docstring": ("bone_400", "bone_600", "italic"),
    "punctuation": ("iron_300", "iron_700", ""),
    "operator": ("rune_400", "rune_600", ""),
    "word_operator": ("rune_400", "rune_600", "bold"),
    # Names
    "variable": ("text", "text", ""),
    "constant": ("warp_400", "warp_600", "bold"),
    "parameter": ("bone_200", "bone_700", "italic"),
    "self": ("bone_400", "bone_600", "italic"),
    "property": ("rune_300", "rune_800", ""),
    "module": ("lichen_300", "lichen_800", ""),
    "function": ("brass_400", "brass_700", ""),
    "function_definition": ("brass_400", "brass_700", "bold"),
    "function_builtin": ("brass_400", "brass_700", "italic"),
    "type": ("verdigris_400", "verdigris_600", ""),
    "type_definition": ("verdigris_400", "verdigris_600", "bold"),
    "type_builtin": ("verdigris_400", "verdigris_600", "italic"),
    "decorator": ("amber_400", "amber_700", "italic"),
    # Keywords
    "keyword": ("fjord_400", "fjord_600", "bold"),
    "declaration": ("kraken_400", "kraken_600", "bold"),
    "modifier": ("kraken_400", "kraken_600", "bold italic"),
    # Data types
    "string": ("plague_400", "plague_600", ""),
    "string_unquoted": ("plague_300", "plague_700", ""),
    "escape": ("rust_300", "rust_700", "bold"),
    "integer": ("thistle_400", "thistle_600", ""),
    "float": ("rust_400", "rust_600", ""),
    "language_constant": ("yggdrasil_400", "yggdrasil_700", "bold italic"),
    "date": ("rune_300", "rune_700", ""),
    # Data files
    "key": ("fjord_400", "fjord_600", ""),
    "anchor": ("warp_400", "warp_600", "italic"),
    "option": ("bone_300", "bone_600", "italic"),
    # Markup
    "tag": ("kraken_300", "kraken_700", ""),
    "attribute": ("brass_400", "brass_700", "italic"),
    "heading": ("fjord_400", "fjord_600", "bold"),
    "strong": ("text", "text", "bold"),
    "emphasis": ("text", "text", "italic"),
    "struck": ("iron_300", "iron_700", "strikethrough"),
    "link": ("fjord_400", "fjord_600", "underline"),
    "invalid": ("blood_400", "blood_600", "underline"),
    "deprecated_code": ("blood_400", "blood_600", "strikethrough"),
    "inserted": ("yggdrasil_400", "yggdrasil_700", ""),
    "deleted": ("blood_400", "blood_700", ""),
    "changed": ("brass_400", "brass_700", ""),
    # CSV columns, ordered so that neighbors differ in hue
    "column_1": ("fjord_400", "fjord_600", "bold"),
    "column_2": ("brass_400", "brass_700", ""),
    "column_3": ("verdigris_400", "verdigris_600", ""),
    "column_4": ("thistle_400", "thistle_600", ""),
    "column_5": ("plague_400", "plague_600", ""),
    "column_6": ("warp_400", "warp_600", ""),
    "column_7": ("rust_400", "rust_600", ""),
    "column_8": ("rune_200", "rune_700", ""),
    "column_9": ("yggdrasil_400", "yggdrasil_700", ""),
    "column_10": ("bone_200", "bone_700", ""),
}

# (name, style, scopes separated with "; "). Later rules win when scopes tie.
TOKEN_RULES = [
    ("Plain code", "variable",
     "source; variable; variable.other; meta.embedded; meta.template.expression; string meta.embedded"),
    ("Comments", "comment", "comment; punctuation.definition.comment"),
    ("Docstrings", "docstring",
     "string.quoted.docstring; string.quoted.docstring punctuation.definition.string; "
     "comment.block.documentation"),
    ("Punctuation", "punctuation",
     "punctuation; meta.brace; punctuation.separator; punctuation.terminator; "
     "punctuation.definition.dictionary; punctuation.definition.array; "
     "punctuation.definition.block.sequence.item.yaml; punctuation.section.embedded"),
    ("Operators", "operator",
     "keyword.operator; punctuation.separator.annotation.result.python; storage.type.function.arrow; "
     "keyword.control.flow.block-scalar; punctuation.definition.logical-expression.shell; "
     "constant.character.escape.line-continuation"),
    ("Word operators", "word_operator",
     "keyword.operator.logical.python; keyword.operator.new; keyword.operator.expression; "
     "keyword.operator.delete; keyword.operator.word"),
    ("Keywords", "keyword",
     "keyword; keyword.control; keyword.other; keyword.other.special-method.dockerfile; "
     "keyword.other.DML.sql; keyword.other.alias.sql; keyword.other.order.sql; keyword.other.sql"),
    ("Declarations", "declaration",
     "storage; storage.type; storage.type.function; storage.type.class; keyword.other.create.sql; "
     "keyword.other.DDL; keyword.other.DDL.create.II.sql; meta.create.sql keyword.other.sql"),
    ("Modifiers", "modifier",
     "storage.modifier; storage.type.function.async; storage.modifier.sql; storage.modifier.shell"),
    ("Constants", "constant", "constant.other.caps; constant.other; variable.other.enummember"),
    ("Parameters", "parameter",
     "variable.parameter; variable.parameter.function-call; variable.parameter.positional; "
     "variable.parameter.function.language.python; string.quoted variable.parameter.positional; "
     "punctuation.definition.variable variable.parameter.positional"),
    ("Self and special variables", "self",
     "variable.language; variable.parameter.function.language.special.self.python; "
     "variable.parameter.function.language.special.cls.python; variable.language.special.shell"),
    ("Properties", "property",
     "variable.other.property; variable.other.object.property; meta.attribute.python; "
     "support.variable.property; constant.other.table-name.sql; variable.other.member"),
    ("Modules and table aliases", "module",
     "entity.name.namespace; entity.name.module; support.module; support.variable.magic.python; "
     "constant.other.database-name.sql; entity.name.type.module; entity.name.label"),
    ("Function calls", "function",
     "entity.name.function; meta.function-call.generic; support.function; "
     "entity.name.command.shell; variable.function"),
    ("Function definitions", "function_definition",
     "meta.function entity.name.function; meta.function.python entity.name.function.python; "
     "entity.name.function.shell; meta.definition.method entity.name.function; "
     "meta.create.sql entity.name.function.sql"),
    ("Built-in functions", "function_builtin",
     "support.function.builtin; support.function.magic; support.function.aggregate.sql; "
     "support.function.expression.sql; entity.name.command.shell support.function.builtin.shell; "
     "entity.name.function.call.shell support.function.builtin.shell"),
    ("Types", "type",
     "entity.name.type; entity.name.class; support.class; entity.other.inherited-class; "
     "support.type.exception; entity.name.type.image"),
    ("Type definitions", "type_definition", "entity.name.type.class; entity.name.type.interface"),
    ("Built-in types", "type_builtin", "support.type; storage.type.sql; support.type.primitive"),
    ("Decorators", "decorator",
     "entity.name.function.decorator; punctuation.definition.decorator; meta.decorator variable; "
     "entity.name.function.decorator support.type; meta.function.decorator support.type"),
    ("Strings", "string",
     "string; punctuation.definition.string; string.unquoted.block; "
     "constant.other.symbol; support.constant.property-value"),
    ("Unquoted strings", "string_unquoted",
     "string.unquoted; string.unquoted.plain; string.unquoted.argument.shell"),
    ("Escapes and placeholders", "escape",
     "constant.character.escape; constant.character.format.placeholder; storage.type.format; "
     "storage.type.string; string.regexp keyword.operator; string.regexp constant; "
     "string.regexp support.other; string.regexp entity.name.tag; string.regexp keyword.control"),
    ("Integers", "integer",
     "constant.numeric; constant.numeric.integer; constant.numeric.dec; storage.type.number"),
    ("Floats", "float",
     "constant.numeric.float; constant.numeric.decimal; constant.numeric.imaginary"),
    ("True, False and null", "language_constant", "constant.language; support.constant.math"),
    ("Dates", "date", "constant.other.timestamp"),
    ("JSON and YAML keys", "key",
     "support.type.property-name; support.type.property-name punctuation; entity.name.tag.yaml; "
     "entity.name.tag.toml; support.type.property-name.toml; keyword.other.definition.ini"),
    ("YAML anchors and aliases", "anchor",
     "variable.other.anchor; variable.other.alias; punctuation.definition.anchor; "
     "punctuation.definition.alias; keyword.control.flow.anchor; keyword.control.flow.alias; "
     "keyword.control.flow.tag; storage.type.tag-handle"),
    ("Command options", "option", "constant.other.option; string.unquoted constant.other.option"),
    ("Tags", "tag", "entity.name.tag"),
    ("Attributes and selectors", "attribute", "entity.other.attribute-name"),
    ("Headings", "heading", "markup.heading; entity.name.section; markup.heading punctuation"),
    ("Bold", "strong", "markup.bold"),
    ("Italic", "emphasis", "markup.italic"),
    ("Struck text", "struck", "markup.strikethrough"),
    ("Links", "link", "markup.underline.link; string.other.link; constant.other.reference.link"),
    ("Inline code", "string_unquoted", "markup.inline.raw; markup.fenced_code.block"),
    ("Code fences", "punctuation",
     "markup.fenced_code.block punctuation.definition.markdown"),
    ("Code fence languages", "type_builtin", "fenced_code.block.language"),
    ("Quotes", "docstring", "markup.quote"),
    ("List markers", "keyword", "punctuation.definition.list.begin.markdown"),
    ("Inserted", "inserted", "markup.inserted"),
    ("Deleted", "deleted", "markup.deleted"),
    ("Changed", "changed", "markup.changed; meta.diff.header; meta.diff.range"),
    ("Invalid", "invalid", "invalid; invalid.illegal"),
    ("Deprecated", "deprecated_code", "invalid.deprecated"),
    ("CSV column 1", "column_1", "rainbow1"),
    ("CSV column 2", "column_2", "keyword.rainbow2"),
    ("CSV column 3", "column_3", "entity.name.function.rainbow3"),
    ("CSV column 4", "column_4", "comment.rainbow4"),
    ("CSV column 5", "column_5", "string.rainbow5"),
    ("CSV column 6", "column_6", "variable.parameter.rainbow6"),
    ("CSV column 7", "column_7", "constant.numeric.rainbow7"),
    ("CSV column 8", "column_8", "entity.name.type.rainbow8"),
    ("CSV column 9", "column_9", "markup.bold.rainbow9"),
    ("CSV column 10", "column_10", "invalid.rainbow10"),
]

# Language servers such as Pylance add these on top of the grammar.
# Python only: other languages mark every `const` as readonly.
SEMANTIC_RULES = [
    ("variable.readonly:python enumMember", "constant"),
    ("builtinConstant", "language_constant"),
    ("parameter", "parameter"),
    ("selfParameter clsParameter", "self"),
    ("property", "property"),
    ("module namespace", "module"),
    ("function method", "function"),
    ("function.declaration method.declaration", "function_definition"),
    ("function.builtin:python function.defaultLibrary magicFunction", "function_builtin"),
    ("class enum interface struct typeParameter type", "type"),
    ("class.declaration enum.declaration interface.declaration", "type_definition"),
    ("class.builtin:python class.defaultLibrary type.defaultLibrary intrinsic", "type_builtin"),
    ("decorator function.decorator:python class.decorator:python", "decorator"),
    ("*.deprecated", "deprecated"),
]

# (style, highlight.js classes). The Markdown preview colors code with highlight.js, not with the
# rules above
PREVIEW_RULES = [
    ("comment", "comment quote"),
    ("docstring", "doctag"),
    ("keyword", "keyword selector-tag"),
    ("function_builtin", "built_in builtin-name"),
    ("function", "title function"),
    ("type", "type class"),
    ("tag", "name tag"),
    ("attribute", "attribute selector-attr selector-class selector-id selector-pseudo"),
    ("key", "attr"),
    ("variable", "subst formula"),
    ("parameter", "params"),
    ("property", "variable template-variable"),
    ("string", "string meta-string"),
    ("escape", "regexp template-tag"),
    ("integer", "number"),
    ("language_constant", "literal symbol"),
    ("decorator", "meta meta-keyword"),
    ("heading", "section"),
    ("operator", "bullet operator"),
    ("string_unquoted", "code"),
    ("link", "link"),
    ("emphasis", "emphasis"),
    ("strong", "strong"),
    ("inserted", "addition"),
    ("deleted", "deletion"),
]
