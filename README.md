# AutoConfluenceNotebook

A comprehensive Workers' Compensation data processing and analysis toolkit that extracts, transforms, and analyzes insurance policy data from JSON sources into structured CSV formats.

## 🚀 Features

- **JSON Data Extraction**: Extract structured data from Workers' Compensation policy JSON files
- **Multi-Entity Processing**: Handle insured entities, transactions, and policy dimensions
- **CSV Export**: Convert complex JSON structures to clean, analysis-ready CSV files
- **PySpark Integration**: Scalable data processing with Apache Spark (optional)
- **Sample Data Generation**: Generate realistic test data for development and testing

## 📁 Project Structure

```
AutoConfluenceNotebook/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── autodocsample.py            # PySpark sample data generator
├── insured_extract.py          # Extract insured entity data
├── transactions_extract.py     # Extract transaction data
├── policy_dim_extract.py       # Extract policy dimension data
├── wcpolicynbsample.json       # Sample New Business policy data
├── wcpolicyendsample.json      # Sample Endorsement policy data
├── insured.csv                 # Generated insured data
├── transactions.csv            # Generated transaction data
├── policy_dimension.csv        # Generated policy dimension data
└── venv/                       # Python virtual environment
```

## 🛠️ Installation

### Prerequisites

- Python 3.8 or higher
- Java 17 or higher (for PySpark functionality)
- Git

### Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/pratik03071995/AutoConfluenceNotebook.git
   cd AutoConfluenceNotebook
   ```

2. **Create and activate virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **For PySpark functionality (optional):**
   ```bash
   pip install pyspark
   export JAVA_HOME=/opt/homebrew/opt/openjdk@17  # macOS with Homebrew
   ```

## 📊 Usage

### Data Extraction Scripts

#### 1. Extract Insured Entity Data
```bash
python insured_extract.py
```
**Input:** `wcpolicynbsample.json`  
**Output:** `insured.csv`

Extracts:
- Legal name, DBA, entity type, FEIN
- Industry classification (system, code, description)
- Contact information (primary, billing)
- Mailing address details

#### 2. Extract Transaction Data
```bash
python transactions_extract.py
```
**Input:** `wcpolicynbsample.json`  
**Output:** `transactions.csv`

Extracts:
- Transaction IDs, types, effective dates
- Premium details (written, annual, deltas)
- Commission information
- Audit and rating adjustments

#### 3. Extract Policy Dimension Data
```bash
python policy_dim_extract.py
```
**Input:** `wcpolicynbsample.json`  
**Output:** `policy_dimension.csv`

Extracts:
- Policy numbers, carrier information
- Effective/expiration dates, status
- Experience modification factors
- Coverage limits and rating details

### Sample Data Generation (PySpark)

Generate realistic test data for development:

```bash
python autodocsample.py
```

This creates:
- Sample policies with realistic data
- Transaction sequences (NB, END, CAN, AUD)
- Policy and transaction dimensions
- Demonstrates PySpark data processing capabilities

## 📋 Data Schema

### Insured Data (`insured.csv`)
| Column | Type | Description |
|--------|------|-------------|
| legalName | String | Legal entity name |
| dba | String | Doing business as name |
| entityType | String | Entity type (Corp, LLC, etc.) |
| fein | String | Federal Employer Identification Number |
| industrySystem | String | Industry classification system |
| industryCode | String | Industry code |
| industryDesc | String | Industry description |
| primaryName | String | Primary contact name |
| primaryEmail | String | Primary contact email |
| mail_line1 | String | Mailing address line 1 |
| mail_city | String | Mailing city |
| mail_state | String | Mailing state |
| mail_postalCode | String | Postal code |

### Transaction Data (`transactions.csv`)
| Column | Type | Description |
|--------|------|-------------|
| transactionId | String | Unique transaction identifier |
| type | String | Transaction type (NB, END, CAN, AUD) |
| effectiveDate | Date | Transaction effective date |
| writtenPremium | Decimal | Written premium amount |
| annualPremium | Decimal | Annual premium amount |
| commission_amount | Decimal | Commission amount |
| delta_writtenPremium | Decimal | Premium change amount |

### Policy Dimension (`policy_dimension.csv`)
| Column | Type | Description |
|--------|------|-------------|
| policyNumber | String | Policy number |
| carrierName | String | Insurance carrier name |
| status | String | Policy status |
| effectiveDate | Date | Policy effective date |
| expirationDate | Date | Policy expiration date |
| experienceMod | Decimal | Experience modification factor |
| limit_BI_AccEachAcc | Decimal | Bodily injury limit per accident |

## 🔧 Configuration

### JSON File Processing

The extraction scripts use a helper function `v()` to handle JSON values that may contain `newValue` fields:

```python
def v(x, default=None):
    """Return newValue if present, else value as-is."""
    if isinstance(x, dict) and "newValue" in x:
        return x.get("newValue", default)
    return x if x is not None else default
```

### Customizing Input Files

Update the `json_path` variable in each extraction script:

```python
json_path = "your_policy_file.json"  # Change this to your file path
```

## 🧪 Testing

Run the sample data generator to test the PySpark functionality:

```bash
# Activate virtual environment
source venv/bin/activate

# Set Java home (if needed)
export JAVA_HOME=/opt/homebrew/opt/openjdk@17

# Run sample generator
python autodocsample.py
```

## 📈 Sample Output

The sample generator creates realistic Workers' Compensation data:

```
Policies (sample):
    policy_number  dec_number  insured_name  carrier  state  class_code  ...
0  WC-212931-0000           1  Acme Widgets 0  PROG-WC     CA       0034  ...
1  WC-993477-0001           1  Acme Widgets 1  ACME        TX       7219  ...

Transactions (sample):
                                  tx_id  policy_number  tx_type  ...
0  6002ded6-76ae-428c-bcb7-b05881d0a046  WC-146019-0004       NB  ...
1  4bdfd882-cf58-45b6-ae41-eb28b066fca7  WC-146019-0004      AUD  ...
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Troubleshooting

### Common Issues

1. **Java Version Error:**
   ```
   UnsupportedClassVersionError: class file version 61.0
   ```
   **Solution:** Install Java 17 or higher and set `JAVA_HOME`

2. **Module Not Found:**
   ```
   ModuleNotFoundError: No module named 'pandas'
   ```
   **Solution:** Activate virtual environment and install dependencies

3. **Permission Denied:**
   ```
   Permission denied to push to repository
   ```
   **Solution:** Fork the repository and update your remote origin

### Getting Help

- Check the [Issues](https://github.com/pratik03071995/AutoConfluenceNotebook/issues) page
- Create a new issue with detailed error information
- Include your Python version, operating system, and error logs

## 🔗 Related Projects

- [Apache Spark](https://spark.apache.org/) - Unified analytics engine
- [Pandas](https://pandas.pydata.org/) - Data manipulation and analysis
- [PySpark](https://spark.apache.org/docs/latest/api/python/) - Python API for Spark

---

**Author:** pratik03071995  
**Last Updated:** January 2025
