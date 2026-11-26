import re


def extract_local_evidence(documents):

    if isinstance(documents, str):
        documents = [documents]

    extracted_sections = []

    heading_pattern = re.compile(
        r"^\s*\d+\.\s+([A-Z][A-Z\s&'-]*)\s*$"
    )

    for document in documents:

        text = getattr(document, "page_content", str(document))
        text = text.replace("\r\n", "\n").strip()

        if not text:
            continue

        destination = None
        description = []
        attractions = []
        activities = []
        current_section = "description"

        def save_destination():

            if not destination:
                return

            evidence = f"\nDESTINATION: {destination}\n"

            description_text = " ".join(description).strip()

            if description_text:
                evidence += f"Description: {description_text}\n"

            if attractions:
                evidence += "\nPopular Attractions:\n"
                for item in dict.fromkeys(attractions):
                    evidence += f"- {item}\n"

            if activities:
                evidence += "\nPopular Activities:\n"
                for item in dict.fromkeys(activities):
                    evidence += f"- {item}\n"

            extracted_sections.append(evidence)

        for line in text.splitlines():

            line = line.strip()

            if not line:
                continue

            # Detect numbered destination headings
            match = heading_pattern.match(line)

            if match:

                save_destination()

                destination = match.group(1).strip().title()

                description = []
                attractions = []
                activities = []

                current_section = "description"
                continue

            lower = line.lower()

            # Detect attraction headings, including inline content
            attraction_match = re.match(
                r"^(?:popular\s+)?attractions(?:\s+include)?\s*:?\s*(.*)$",
                lower
            )

            if attraction_match:

                current_section = "attractions"

                remaining = re.sub(
                    r"^(?:popular\s+)?attractions(?:\s+include)?\s*:?\s*",
                    "",
                    line,
                    flags=re.IGNORECASE
                ).strip()

                if remaining:
                    attractions.append(remaining)

                continue

            # Detect activity headings, including inline content
            activity_match = re.match(
                r"^(?:popular\s+)?activities(?:\s+include)?\s*:?\s*(.*)$",
                lower
            )

            if activity_match:

                current_section = "activities"

                remaining = re.sub(
                    r"^(?:popular\s+)?activities(?:\s+include)?\s*:?\s*",
                    "",
                    line,
                    flags=re.IGNORECASE
                ).strip()

                if remaining:
                    activities.append(remaining)

                continue

            # Remove bullet markers
            item = re.sub(r"^[-•]\s*", "", line).strip()

            if not item:
                continue

            if current_section == "description":
                description.append(item)

            elif current_section == "attractions":
                attractions.append(item)

            elif current_section == "activities":
                activities.append(item)

        # Save final destination
        save_destination()

    if not extracted_sections:
        return "No destination evidence could be extracted."

    return "\n".join(extracted_sections)


if __name__ == "__main__":

    from pathlib import Path

    guide_path = Path("documents/kerala_travel_guide.txt")

    if not guide_path.exists():
        print("Travel guide file not found.")

    else:
        guide_text = guide_path.read_text(encoding="utf-8")

        print("\nEXTRACTED TRAVEL EVIDENCE")
        print("------------------------")

        print(extract_local_evidence(guide_text))