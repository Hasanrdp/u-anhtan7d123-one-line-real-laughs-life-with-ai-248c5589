import hashlib
import os

LINE = (
    "My AI assistant apologized so sincerely for hallucinating that I "
    "forgave it, thanked it, and tried to book the fake restaurant."
)
EXPECTED_BYTES = 127
EXPECTED_SHA256 = "f3695013526c8206fad68e40aa483c6a7572edb9eca96d308ba9b6953f8c8822"


def main():
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 140
    assert len(data) == EXPECTED_BYTES
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
