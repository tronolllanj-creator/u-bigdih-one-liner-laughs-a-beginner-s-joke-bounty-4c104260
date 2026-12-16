import os
import sys

LINE = "My houseplant outperforms my 401(k) and knows it, photosynthesizing smugly."

def main():
    # Get output directory from env, default /output
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Create output directory if needed
    os.makedirs(out_dir, exist_ok=True)
    
    # Build content: LINE + newline
    content = LINE + "\n"
    
    # Validate length, non-blank text, and exactly one trailing newline.
    if not (1 <= len(content) <= 200 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("Validation failed")
    
    # Primary output path
    out_path = os.path.join(out_dir, "entry.txt")
    
    # Write primary output
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    # Best-effort write to /output/entry.txt if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass  # ignore errors
    
    # Print output path and character count
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
