"""Entry script for the payday wallet prompt"""
import os

LINE = "I bled to the $1,204 rent at 12:01am, leaving only a faded movie theater receipt and a single twist-tie from a takeout box."

def main():
    # Validate
    content = LINE
    assert 1 <= len(content) <= 200, "Invalid length"
    assert not content.isspace(), "Only whitespace"
    lines = content.split("\n")
    assert len(lines) == 1, "Not exactly one line"
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"Wrote {output_path} (200-char gate respected)")
    print(len(content))

    if os.path.abspath(output_dir) != os.path.abspath("/output"):
        try:
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

if __name__ == "__main__":
    main()