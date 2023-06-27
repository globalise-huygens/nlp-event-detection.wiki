"""
Convert the Event wiki page to JSON tagset files that can be 
imported in the INCEPTiON Annotation tool. 
"""

import datetime
import json

import markdown

PREFIX = "https://github.com/globalise-huygens/nlp-event-detection/wiki#"

SKIPHEADERS = (
    "Dynamic events that do not automatically implicate a change of state",
    "Static events that are not automatically implicated by any dynamic event",
)


def read_markdown_file(file_path):
    with open(file_path, "r") as file:
        return file.read()


def extract_events(html_content):
    header_hierarchy = []
    for line in html_content.split("\n"):
        if line.startswith("<h"):
            level = int(line[2])
            text = line.split(">", 1)[1].split("</", 1)[0]
            header_hierarchy.append((level, text))

    headers = set()
    for level, header in header_hierarchy:
        if level == 1:  # For main header
            continue
        if "<a" in header:  # Only the label
            header = header.split('">', 1)[1]
        if header in SKIPHEADERS:  # Skip predefined headers
            continue

        url = PREFIX + header.replace(" ", "")

        headers.add((header, url))

    return sorted(headers)


def extract_arguments(html_content):
    arguments = set()
    for line in html_content.split("\n"):
        if line.startswith("<li"):
            text = line.split("<li>", 1)[1].split("</li>", 1)[0]

            argument = text.split(" = ", 1)[0]
            arguments.add(argument)

    return sorted(arguments)


def write_event_json(events):
    tags = []

    for event, url in events:
        tags.append({"tag_name": event, "tag_description": url})

    data = {
        "name": "GLOBALISE Annotation 2023 - Events",
        "description": datetime.date.isoformat(datetime.date.today()),
        "language": "en",
        "tags": tags,
        "create_tag": False,
    }

    with open("events.json", "w") as file:
        file.write(json.dumps(data, indent=4))


def write_argument_json(arguments):
    tags = []

    for argument in arguments:
        tags.append({"tag_name": argument, "tag_description": None})

    data = {
        "name": "GLOBALISE Annotation 2023 - Events (arguments)",
        "description": datetime.date.isoformat(datetime.date.today()),
        "language": "en",
        "tags": tags,
        "create_tag": False,
    }

    with open("arguments.json", "w") as file:
        file.write(json.dumps(data, indent=4))


if __name__ == "__main__":
    markdown_content = read_markdown_file("Home.md")
    html_content = markdown.markdown(markdown_content)

    events = extract_events(html_content)
    arguments = extract_arguments(html_content)

    write_event_json(events)
    write_argument_json(arguments)
