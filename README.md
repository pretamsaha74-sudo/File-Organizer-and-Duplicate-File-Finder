# File-Organizer-and-Duplicate-File-Finder
## Features

1.  **Organize Files** -- moves files into category folders such as
    `Documents`, `Images`, and `Others`.
2.  **Find Duplicate Files** -- identifies duplicate groups using file
    size and SHA-256 hash comparison. It does not delete or modify
    files.
3.  **Search File** -- searches for a file by name.
4.  **Display File Report** -- displays total file count and size, with
    category-wise details.
5.  **Exit** -- closes the program.

## Requirements

-   Python 3 installed.
-   No third-party packages are required; the project uses Python's
    standard library.

## Project Entry File

The entry-point file is **`mini_project.py`**.

The screenshots show it in:

``` text
Desktop/mini project/Code/mini_project.py
```

## Setup Instructions

1.  Install Python 3 if it is not already installed.
2.  Save the project source code as `mini_project.py`.
3.  Open PowerShell or Command Prompt.
4.  Prepare a folder containing sample files, for example `C:\my files`.
5.  Use a test copy of your files first: the organize option moves files
    into category subfolders.

## How to Run

In PowerShell, run:

``` powershell
python -u "C:\Users\preta\Desktop\mini project\Code\mini_project.py"
```

If the terminal is already open in the folder containing the file, run:

``` powershell
python mini_project.py
```

Choose an option from the menu and enter the folder path when prompted.

## Expected Sample Output

These examples reproduce the console output shown in the supplied
screenshots. Actual results depend on the files in the selected folder.

### 1. Organize Files

``` text
========================================
 FILE ORGANIZER AND DUPLICATE FILE FINDER
========================================
1. Organize Files
2. Find Duplicate Files
3. Search File
4. Display File Report
5. Exit
Enter your choice (1-5): 1
Enter folder path: C:\my files
Moved: incomerecertificate.pdf -> Documents/
Moved: passbook.pdf -> Documents/
Moved: Ration card.pdf -> Documents/
Moved: Ration card_1.pdf -> Documents/
Moved: sign.jpeg -> Images/
Moved: voter card.pdf -> Documents/
Moved: YouTube.lnk -> Others/

Organization complete. Files moved: 7
```

### 2. Display File Report

``` text
========================================
 FILE ORGANIZER AND DUPLICATE FILE FINDER
========================================
1. Organize Files
2. Find Duplicate Files
3. Search File
4. Display File Report
5. Exit
Enter your choice (1-5): 4
Enter folder path: C:\my files

========== FILE REPORT ==========
Total files: 7
Total size: 0.80 MB

Category-wise details:
Documents          5 file(s)  0.74 MB
Images             1 file(s)  0.06 MB
Others             1 file(s)  0.00 MB
```

### 3. Find Duplicate Files

``` text
========================================
 FILE ORGANIZER AND DUPLICATE FILE FINDER
========================================
1. Organize Files
2. Find Duplicate Files
3. Search File
4. Display File Report
5. Exit
Enter your choice (1-5): 2
Enter folder path: C:\my files

Files scanned: 9
Duplicate groups found: 2

Duplicate Group 1:
  C:\my files\Ration card.pdf
  C:\my files\Documents\Ration card_1.pdf

Duplicate Group 2:
  C:\my files\YouTube.lnk
  C:\my files\Others\YouTube.lnk

Note: No files were deleted or changed.
```

## Notes

-   The sample output is based on the supplied screenshots. Your results
    may differ depending on the selected folder's contents.
-   Organizing moves files into category folders. Test with a copy of
    your files first.
-   Duplicate detection reports matching files; it does not delete or
    change them.
-   The file report includes files in the selected folder and its
    subfolders.

## Troubleshooting

-   **`python` is not recognized:** Install Python and enable the option
    to add Python to PATH, then reopen the terminal.
-   **Invalid folder path:** Check that the path exists and points to a
    folder, not an individual file.
-   **Permission error:** Use a folder for which your Windows account
    has read/write permission.

## Project Information

-   **Project title:** File Organizer and Duplicate File Finder
-   **Entry file:** `mini_project.py`
-   **Interface:** Python command-line menu
