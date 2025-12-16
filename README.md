# PAN-validation
This script cleans and validates PAN numbers from an Excel dataset. It removes missing, duplicate, and improperly formatted PANs using defined rules. Finally, it classifies PANs as valid or invalid and exports the results to a new Excel file.

Problem Statement: PAN Card Data Cleaning and Validation System

Background


In many financial and government systems, PAN (Permanent Account Number) data is collected from multiple sources. Due to manual entry, system errors, or inconsistent formats, PAN numbers often contain issues such as missing values, extra spaces or lowercase characters, duplicate records, invalid formats, and illogical patterns like repeated or sequential characters. Such inaccuracies can lead to compliance issues, failed KYC checks, and incorrect reporting. Therefore, a robust data cleaning and validation mechanism is required to ensure data quality.

Objective


The objective of this project is to clean, validate, and analyze PAN card numbers stored in an Excel dataset and generate a validated output file that classifies each PAN as Valid or Invalid.

Input


The input consists of an Excel file named pan dataset.xlsx containing a column called Pan_Numbers with PAN card values. The data may include blank values, lowercase characters, leading or trailing spaces, duplicate PAN numbers, and incorrect or fake PAN formats.

Data Cleaning Requirements


The system performs standardization by converting all PAN values to uppercase, removing leading and trailing spaces, and ensuring the column data type is string. It handles missing values by removing records where the PAN number is empty or missing. Duplicate PAN numbers are identified and removed, retaining only the first occurrence.

Validation Rules


Each PAN number is validated based on the official PAN structure and logical rules. The PAN must be exactly 10 characters long and follow the format AAAAA9999A, where the first five characters are uppercase alphabets, the next four characters are digits, and the last character is an uppercase alphabet. The PAN should not contain identical adjacent characters and should not consist of fully sequential characters. Any PAN violating these rules is marked as Invalid.

Processing Logic


After cleaning, each PAN number is passed through validation checks. Based on the result, it is assigned a status of Valid or Invalid. The system also maintains counts of total records, valid records, invalid records, and missing records before cleaning.

Output


The console displays a sample data preview along with the total number of records and the counts of valid, invalid, and missing PAN numbers. The final output is an Excel file named pan result.xlsx with a sheet called Pan validations containing the Pan_Numbers column and their corresponding validation status.

Expected Outcome


The result is a clean and deduplicated dataset with accurate PAN classification, improving data quality for KYC, compliance, and reporting systems.


