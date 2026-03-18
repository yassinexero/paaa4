import sys


def main() -> None:
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")

    try:
        archivist_id: str = input(
            "Input Stream active. Enter archivist ID: "
        )
        status_report: str = input(
            "Input Stream active. Enter status report: "
        )

        print(
            f"\n[STANDARD] Archive status from {archivist_id}: "
            f"{status_report}"
        )

        print(
            "[ALERT] System diagnostic: "
            "Communication channels verified",
            file=sys.stderr
        )

        print("[STANDARD] Data transmission complete")

        print("\nThree-channel communication test successful.")

    except KeyboardInterrupt:
        print(
            "\n[ALERT] Communication interrupted by user.",
            file=sys.stderr
        )    

    except Exception:
        print(
            "\nERROR: Communication system failure.",
            file=sys.stderr
        )


if __name__ == "__main__":
    main()
