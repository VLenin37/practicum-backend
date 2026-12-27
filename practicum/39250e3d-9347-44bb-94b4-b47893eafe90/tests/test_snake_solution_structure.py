import ast
import pathlib
import unittest

SOLUTION = (
    pathlib.Path(__file__).resolve().parents[1] / "solution" / "the_snake.py"
)


class SnakeSolutionStructureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = SOLUTION.read_text(encoding="utf-8")
        cls.tree = ast.parse(cls.source)
        cls.classes = {
            node.name: node
            for node in cls.tree.body
            if isinstance(node, ast.ClassDef)
        }
        cls.functions = {
            node.name: node
            for node in cls.tree.body
            if isinstance(node, ast.FunctionDef)
        }
        cls.constants = set()
        for node in cls.tree.body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        cls.constants.add(target.id)
                    elif isinstance(target, ast.Tuple):
                        for element in target.elts:
                            if isinstance(element, ast.Name):
                                cls.constants.add(element.id)

    def methods_of(self, class_name):
        node = self.classes[class_name]
        return {
            item.name
            for item in node.body
            if isinstance(item, ast.FunctionDef)
        }

    def test_classes_exist_and_inherit(self):
        self.assertIn("GameObject", self.classes)
        self.assertIn("Apple", self.classes)
        self.assertIn("Snake", self.classes)
        apple_bases = [ast.unparse(b) for b in self.classes["Apple"].bases]
        snake_bases = [ast.unparse(b) for b in self.classes["Snake"].bases]
        self.assertIn("GameObject", apple_bases)
        self.assertIn("GameObject", snake_bases)

    def test_game_object(self):
        self.assertTrue(
            {"__init__", "draw"} <= self.methods_of("GameObject")
        )
        self.assertIn("self.position", self.source)
        self.assertIn("self.body_color", self.source)

    def test_apple(self):
        self.assertTrue(
            {"__init__", "randomize_position", "draw"}
            <= self.methods_of("Apple")
        )

    def test_snake(self):
        self.assertTrue(
            {
                "__init__",
                "update_direction",
                "move",
                "draw",
                "get_head_position",
                "reset",
            }
            <= self.methods_of("Snake")
        )
        for name in (
            "self.positions",
            "self.direction",
            "self.next_direction",
            "self.length",
            "self.last",
        ):
            self.assertIn(name, self.source)

    def test_module_elements(self):
        for name in (
            "SCREEN_WIDTH",
            "SCREEN_HEIGHT",
            "GRID_SIZE",
            "GRID_WIDTH",
            "GRID_HEIGHT",
            "BOARD_BACKGROUND_COLOR",
            "UP",
            "DOWN",
            "LEFT",
            "RIGHT",
            "screen",
            "clock",
        ):
            self.assertIn(name, self.constants, msg=name)
        self.assertIn("handle_keys", self.functions)
        self.assertIn("main", self.functions)
        self.assertIn("if __name__ == '__main__':", self.source)

    def test_docstrings_present(self):
        for node in list(self.classes.values()) + list(self.functions.values()):
            self.assertIsNotNone(ast.get_docstring(node), msg=node.name)

    def test_line_length(self):
        for number, line in enumerate(self.source.splitlines(), start=1):
            self.assertLessEqual(len(line), 79, msg=f"line {number}: {line}")


if __name__ == "__main__":
    unittest.main()
