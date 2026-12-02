# Arctic communities report: git branching practice

Template repository for the [Week 10 discussion section](https://meds-eds-220.github.io/MEDS-eds-220-course/discussion-sections/ds10-scripts-branching.html) of EDS 220 - Working with Environmental Datasets. You will compare an exploratory notebook with a script that prints a short report, run the script from the terminal, and practice git branching and pull requests with a partner. Course website: <https://meds-eds-220.github.io/MEDS-eds-220-course/>

## Repository layout

| Path | Contents |
|------|----------|
| `arctic-communities-exploration.ipynb` | Exploratory notebook: step-by-step look at the Arctic communities data |
| `arctic_report.py` | Script with only the code needed to print the report |

## Usage

Create your own repository from this template with **Use this template > Create a new repository**, then clone it. To print the report, run the script from a terminal inside the repository, using the course environment (see [setting up the conda environment](https://meds-eds-220.github.io/MEDS-eds-220-course/setup/setup-conda-env.html)):

```bash
# Activate the course environment
conda activate eds220-env

# Run the script: it prints the report in the terminal
python arctic_report.py
```

Both the notebook and the script read the data directly from its URL, so there is nothing to download.

## Data

- List of Arctic communities and their location, created by the Alaska Native Tribal Health Consortium: <https://search.dataone.org/view/doi%3A10.18739%2FA28S4JQ80>

## Contribute

📝 If you have suggestions on how to correct, improve, or expand these materials, please email the course instructor at c_galazgarcia@ucsb.edu or [file a GitHub issue](https://github.com/MEDS-eds-220/MEDS-eds-220-course/issues) in the course repository.

## Authors

These materials were developed by [Carmen Galaz García](https://github.com/carmengg).

## License

The code in this repository is licensed under the [MIT License](LICENSE).
