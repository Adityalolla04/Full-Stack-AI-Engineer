def main():
    study_minutes = [10, 20, 30, 40]
    second_session = study_minutes[1]
    total_minutes = sum(study_minutes)
    reversed_words = " ".join("practice makes progress".split()[::-1])

    print(f"Second session: {second_session} minutes")
    print(f"Total study time: {total_minutes} minutes")
    print(f"Words in reverse order: {reversed_words}")


if __name__ == "__main__":
    main()
