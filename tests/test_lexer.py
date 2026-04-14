from __future__ import annotations

import unittest

from lexico import build_default_analyzer


class LexicalAnalyzerTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.analyzer = build_default_analyzer()

    def test_recognizes_reserved_words_and_variable_labels(self) -> None:
        result = self.analyzer.analyze("se sai foi fe aie ee")
        self.assertEqual(result.tape, ["E1", "E2", "E3", "E4", "E4", "E4"])
        self.assertEqual(
            [entry.label for entry in result.symbol_table],
            ["SE", "SAI", "FOI", "ROTULO_VARIAVEL", "ROTULO_VARIAVEL", "ROTULO_VARIAVEL"],
        )

    def test_tracks_lines_and_lexical_errors(self) -> None:
        result = self.analyzer.analyze("se\n@\nfae")
        self.assertEqual(result.tape, ["E1", "X", "E4"])
        self.assertEqual(result.symbol_table[0].line, 1)
        self.assertEqual(result.symbol_table[1].line, 2)
        self.assertEqual(result.symbol_table[2].line, 3)
        self.assertEqual(result.errors[0].lexeme, "@")

    def test_rejects_strings_outside_the_regular_grammar(self) -> None:
        result = self.analyzer.analyze("e foi")
        self.assertEqual(result.tape, ["X", "E3"])
        self.assertEqual(result.symbol_table[0].label, "ERRO_LEXICO")
        self.assertEqual(result.symbol_table[1].label, "FOI")


if __name__ == "__main__":
    unittest.main()
