def is_correct_bracket_seq(s: str) -> bool:
    literals = {"(": ")",
                "[": "]",
                "{": "}"
                }
    if len(s) % 2 != 0: return False

    for i in range(len(s) // 2):
        if literals[s[i]] != s[-i - 1]:
            return False
    return True


print(is_correct_bracket_seq(""))
