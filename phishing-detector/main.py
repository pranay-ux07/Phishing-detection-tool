from analyzer import analyze_url
import csv

def save_report(data):
    with open("report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["URL", "Result", "Score"])

        for row in data:
            writer.writerow(row)

def main():
    print("🌐 Phishing URL Detector\n")

    results = []

    choice = input("1. Single URL\n2. Bulk from file\nChoose option: ")

    if choice == "1":
        url = input("Enter URL: ")
        result, reasons, score = analyze_url(url)

        print("\nResult:", result)
        print("Score:", score)

        if reasons:
            print("\nReasons:")
            for r in reasons:
                print("-", r)

        results.append([url, result, score])

    elif choice == "2":
        file_name = input("Enter file name (e.g., sample_urls.txt): ")

        try:
            with open(file_name, "r") as file:
                for url in file:
                    url = url.strip()
                    result, _, score = analyze_url(url)
                    results.append([url, result, score])

            print("\nBulk analysis completed!")

        except FileNotFoundError:
            print("File not found!")

    else:
        print("Invalid choice")

    if results:
        save_report(results)
        print("Report saved as report.csv")

if __name__ == "__main__":
    main()