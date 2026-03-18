def main() -> None:
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===")

    filename: str = "new_discovery.txt"

    print(f"\nInitializing new storage unit: {filename}")

    file = None
    try:
        file = open(filename, "w")

        print("Storage unit created successfully...\n")
        print("Inscribing preservation data...")

        file.write("[ENTRY 001] New quantum algorithm discovered\n")
        file.write("[ENTRY 002] Efficiency increased by 347%\n")
        file.write("[ENTRY 003] Archived by Data Archivist trainee")

        print("[ENTRY 001] New quantum algorithm discovered")
        print("[ENTRY 002] Efficiency increased by 347%")
        print("[ENTRY 003] Archived by Data Archivist trainee")

        print("\nData inscription complete. Storage unit sealed.")
        print(f"Archive '{filename}' ready for long-term preservation.")

    except Exception as e:
        print(f"ERROR: {e}")

    finally:
        if file:
            file.close()


if __name__ == "__main__":
    main()
