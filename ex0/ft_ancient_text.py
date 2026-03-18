def main() -> None:
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===")

    filename: str = "ancient_fragment.txt"

    print(f"\nAccessing Storage Vault: {filename}")

    file = None
    try:
        file = open(filename, "r")

        print("Connection established...\n")
        print("RECOVERED DATA:")

        content = file.read()
        print(content, end="")

        print("\n\nData recovery complete. Storage unit disconnected.")
        

    except FileNotFoundError:
        print("ERROR: Storage vault not found. Run data generator first.")

    except Exception as e:
        print(f"ERROR: Unexpected issue during data recovery. {e}")

    finally:
        if file:
            file.close()


if __name__ == "__main__":
    main()
