import os
import sys

def main() -> None:
    """Write a single funny excuse line to the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    LINE = "Roommate's shower concert ran three encores and the only bathroom has no backup exit"
    content = LINE + "\n"
    
    # Validate
    if not (1 <= len(content) <= 140 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("Content validation failed")
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print("late excuse shipped:", len(LINE), "chars")

if __name__ == "__main__":
    main()
