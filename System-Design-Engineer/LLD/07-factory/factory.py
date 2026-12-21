"""Create format-specific parsers behind one shared parsing operation."""


class TextParser:
    def parse(self, content):
        return content.split()


class CsvParser:
    def parse(self, content):
        return [row.split(",") for row in content.splitlines()]


class ParserFactory:
    @staticmethod
    def create(file_type):
        parsers = {"txt": TextParser, "csv": CsvParser}
        try:
            return parsers[file_type]()
        except KeyError as error:
            raise ValueError(f"unsupported file type: {file_type}") from error


def main():
    for file_type, sample in (("txt", "two words"), ("csv", "a,b\nc,d")):
        print(file_type, "->", ParserFactory.create(file_type).parse(sample))


if __name__ == "__main__":
    main()
