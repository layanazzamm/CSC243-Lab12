def main():
    scores = {}

    try:
        with open("scores.txt", "r") as file:
            for line in file:
                name, score = line.strip().split(",")

                try:
                    score = int(score)
                except ValueError:
                    continue

                scores[name] = score

        print(scores["Karim"])
        print(len(scores))

        scores["Maya"] = 88

        if "Nour" in scores:
            del scores["Nour"]

        with open("scores.txt", "w") as file:
            for name in scores:
                file.write(f"{name},{scores[name]}\n")

        with open("pass.txt", "w") as file:
            for name in scores:
                if scores[name] >= 60:
                    file.write(f"{name}\n")

    except FileNotFoundError:
        print("File not found.")


if __name__ == "__main__":
    main()
