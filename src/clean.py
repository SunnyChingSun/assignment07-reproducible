from pathlib import Path

import pandas as pd


VALID_EVENT_TYPES = {"click", "login", "purchase", "scroll", "view"}


def main() -> None:
    input_path = Path("data/raw/events.csv")
    output_path = Path("data/clean/events.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(input_path)

    # Drop rows with missing values in any original field
    df = df.dropna()

    # Keep only valid event types
    df = df[df["event_type"].isin(VALID_EVENT_TYPES)]

    # Convert duration_seconds to numeric
    df["duration_seconds"] = pd.to_numeric(df["duration_seconds"], errors="coerce")

    # Drop rows with invalid/non-numeric duration
    df = df.dropna()

    # Keep only positive integer durations
    df = df[df["duration_seconds"] > 0]
    df = df[df["duration_seconds"] % 1 == 0]

    # Save duration_seconds as an actual integer, not 46.0
    df["duration_seconds"] = df["duration_seconds"].astype(int)

    # Parse timestamps with mixed formats
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce", format="mixed")

    # Drop rows with invalid timestamps
    df = df.dropna()

    # Normalize timestamp to ISO 8601 format
    df["timestamp"] = df["timestamp"].dt.strftime("%Y-%m-%dT%H:%M:%S")

    df.to_csv(output_path, index=False)


if __name__ == "__main__":
    main()