#bulk file rename tool.
import os

def bulk_rename(folder_path, prefix):
    try:
        files = os.listdir(folder_path)
        count = 1

        for file in files:

            # Skip system files
            if file.lower() == "desktop.ini":
                continue

            old_path = os.path.join(folder_path, file)

            if os.path.isfile(old_path):
                extension = os.path.splitext(file)[1]
                new_name = f"{prefix}_{count}{extension}"
                new_path = os.path.join(folder_path, new_name)

                os.rename(old_path, new_path)
                print(f"Renamed: {file} -> {new_name}")

                count += 1

        print("All files renamed successfully!")

    except Exception as e:
        print("Error:", e)


folder = input("Enter folder path: ")
prefix = input("Enter new file prefix: ")

bulk_rename(folder, prefix)