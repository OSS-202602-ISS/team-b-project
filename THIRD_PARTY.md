
# Third-Party Open Source Used

Required deliverable. List every library your tool depends on, with the license it is distributed under and what you use it for.

| **Library**   | **Version** | **License**  | **What we use it for**                         |
| ------------- | ----------- | ------------ | ---------------------------------------------- |
| pandas        | 3.0.5       | BSD-3-Clause | Reading the input CSV into records             |
| PyYAML        | 6.0.3       | MIT          | Reading `config.yaml`                          |
| rich          | 15.0.0      | MIT          | Printing the result table in the terminal      |
| openpyxl      | 3.1.5       | MIT          | Writing the Excel output file (through pandas) |
| loguru        | 0.7.3       | MIT          | Logging what the tool did                      |
| python-dotenv | 1.2.3       | BSD-3-Clause | Loading environment variables                  |
| pytest        | 9.1.1       | MIT          | Running automated tests                        |

## What each license asks of you

- **MIT / BSD-3-Clause:** Keep the copyright notice and license text with any copy you distribute.
- If you add a library under a copyleft license (GPL, AGPL), ask the instructor first because it may affect your project's license.

## How to check a library's license

1. Find the library's repository from its PyPI page under Project links.
2. Check the license information in the repository.
3. If the license is unclear, open the `LICENSE` file and check its name.
4. If you cannot find a license, ask the instructor before using the library.
