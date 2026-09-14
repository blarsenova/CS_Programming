
from dataclasses import dataclass
from enum import Enum



class TokenType(str, Enum):

    PLUS = "+"
    MINUS = "-"
    STAR = "*"
    SLASH = "/"
    LPAREN = "("
    RPAREN = ")"


    INT = "INT"
    FLOAT = "FLOAT"
    IDENTIFIER = "IDENTIFIER"
    EOF = "EOF"


@dataclass
class Token:
    type: TokenType
    lexeme: str =""
    value: object = None
    line: int = 1
    column: int = 1

    def __repr__(self):
        if self.value is not None:
            return f"{self.type.name}:{self.value}"
        return f"{self.type.name}"