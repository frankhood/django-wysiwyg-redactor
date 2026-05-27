from html5lib.filters.sanitizer import Filter as SanitizerFilter


class AllowTokenParser:
    def parse(self, attribute, val):
        raise NotImplementedError


class TextSanitizer(SanitizerFilter):
    allow_token_parsers = []  # type: ignore[var-annotated]

    def sanitize_token(self, token):
        if token.get("type") in ("StartTag", "EmptyTag") and token.get("data"):
            extra = set()
            for (namespace, name), value in token["data"].items():
                for parser in self.allow_token_parsers:
                    if parser().parse(name, value):
                        extra.add((namespace, name))
            if extra:
                original = self.allowed_attributes
                self.allowed_attributes = frozenset(original | extra)
                try:
                    return super().sanitize_token(token)
                finally:
                    self.allowed_attributes = original
        return super().sanitize_token(token)
