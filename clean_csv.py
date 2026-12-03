import csv

with open("Trending_Tech.csv", "r", newline="", encoding="utf-8-sig") as source:
    reader = csv.reader(source)
    header = next(reader)

    with open("Trending_Tech_Clean.csv", "w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(header[:9])

        for row in reader:
            if row and row[0].strip():
                writer.writerow(row[:9])

print("Clean CSV created successfully.")