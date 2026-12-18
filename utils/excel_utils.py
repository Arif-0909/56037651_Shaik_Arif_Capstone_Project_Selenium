from pathlib import Path
from openpyxl import load_workbook


class ExcelUtils:
    @staticmethod
    def get_login_credentials(file_path, sheet_name="Credentials"):
        # Read the first data row from the Excel sheet.
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(
                f"Excel test data file not found: {path.resolve()}"
            )

        workbook = load_workbook(path, data_only=True)
        if sheet_name not in workbook.sheetnames:
            raise ValueError(
                f"Sheet '{sheet_name}' not found. Available sheets: {workbook.sheetnames}"
            )

        sheet = workbook[sheet_name]
        user_id = sheet["A2"].value
        password = sheet["B2"].value
        workbook.close()

        if not user_id or not password or str(user_id).startswith("ENTER_") or str(password).startswith("ENTER_"):
            raise ValueError(
                "Please enter your generated User ID in cell A2 and Password in cell B2 "
                "of test_data/TestData.xlsx."
            )

        return str(user_id).strip(), str(password).strip()
