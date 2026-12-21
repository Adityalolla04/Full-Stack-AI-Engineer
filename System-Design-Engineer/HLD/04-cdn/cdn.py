"""Simulate an edge cache serving public course images."""


class EdgeCache:
    def __init__(self, origin):
        self.origin = origin
        self.objects = {}

    def fetch(self, key):
        if key in self.objects:
            return self.objects[key], "edge hit"
        value = self.origin[key]
        self.objects[key] = value
        return value, "origin fetch"


def main():
    origin = {"course-42/cover-v3.jpg": "synthetic-image-bytes"}
    edges = {"west": EdgeCache(origin), "east": EdgeCache(origin)}
    for region in ("west", "west", "east"):
        image, source = edges[region].fetch("course-42/cover-v3.jpg")
        print(f"{region}: {source}, {len(image)} synthetic bytes")


if __name__ == "__main__":
    main()
