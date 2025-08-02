from project_name.moduleA.operations import add


def main():
    print(f"Running: {__name__}")
    sum_result = add(5, 3)
    print(f"Sum: {sum_result}")


if __name__ == "__main__":
    main()
