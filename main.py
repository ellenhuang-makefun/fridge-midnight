import os
ENTRY = (
"I shaved my bite marks off the cheese block at midnight so my wife would blame mice with standards."
)
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
