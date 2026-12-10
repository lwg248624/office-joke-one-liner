import os

LINE = (
    "I ended an email with 'per my last email' today, "
    "and HR stopped by to ask if everything was okay at home."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
