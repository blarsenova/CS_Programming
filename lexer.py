from tokens import Token, TokenType

DIGITS = '0123456789'

class Error:
    def __init__(self, error_name, details):
        self.error_name = error_name
        self.details = details

    def as_string(self):
        return f'{self.error_name}: {self.details}'


class IllegalCharError(Error):
    def __init__(self, details):
        super().__init__('Illegal Character', details)


class Lexer:
    def __init__(self, text):
        self.text = text
        self.position = -1
        self.current_char = None
        self.advance()

    def advance(self):
        self.position += 1
        self.current_char = self.text[self.position] if self.position < len(self.text) else None

    def make_tokens(self):
        tokens = []

        while self.current_char is not None:
            if self.current_char in ' \t':
                self.advance()
            elif self.current_char in DIGITS:
                tokens.append(self.make_number())
            elif self.current_char == '+':
                tokens.append(Token(TokenType.PLUS, '+'))
                self.advance()
            elif self.current_char == '-':
                tokens.append(Token(TokenType.MINUS, '-'))
                self.advance()
            elif self.current_char == '*':
                tokens.append(Token(TokenType.STAR, '*'))
                self.advance()
            elif self.current_char == '/':
                tokens.append(Token(TokenType.SLASH, '/'))
                self.advance()
            elif self.current_char == '(':
                tokens.append(Token(TokenType.LPAREN, '('))
                self.advance()
            elif self.current_char == ')':
                tokens.append(Token(TokenType.RPAREN, ')'))
                self.advance()
            else:
                char = self.current_char
                self.advance()
                return [], IllegalCharError("'" + char + "'")

        return tokens, None

    def make_number(self):
        num_str = ''
        dot_count = 0

        while self.current_char is not None and self.current_char in DIGITS + '.':
            if self.current_char == '.':
                if dot_count == 1:
                    break
                dot_count += 1
                num_str += '.'
            else:
                num_str += self.current_char
            self.advance()

        if dot_count == 0:
            return Token(type=TokenType.INT, lexeme=num_str, value=int(num_str))
        else:
            return Token(type=TokenType.FLOAT, lexeme=num_str, value=float(num_str))


#######################################
# RUN
#######################################

def run(text):
    lexer = Lexer(text)
    tokens, error = lexer.make_tokens()

    return tokens, error