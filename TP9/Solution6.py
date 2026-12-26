class Researcher:
    def __init__(self, researcher_name, researcher_id):
        self.researcher_name = researcher_name
        self.researcher_id = researcher_id

    def __str__(self):
        return f"{self.researcher_name} (ID: {self.researcher_id})"


class Dataset:
    def __init__(self, dataset_name, file_path, records):
        self.dataset_name = dataset_name
        self.file_path = file_path
        self.records = records

    def __str__(self):
        return f"{self.dataset_name} | {self.file_path} ({self.records} records)"


class Experiment:
    def __init__(self, exp_name, model_name, researcher=None, dataset=None):
        self.exp_name = exp_name
        self.model_name = model_name
        # Object Interaction: Experiment uses a Researcher and a Dataset
        self.researcher = researcher
        self.dataset = dataset

    def __str__(self):
        info = f"{self.exp_name} | Model: {self.model_name}"
        if self.dataset:
            info += f" | Data: {self.dataset.dataset_name}"
        if self.researcher:
            info += f" | By: {self.researcher.researcher_name}"
        return info


class DataScienceProject:
    def __init__(self, project_name):
        self.project_name = project_name
        # Aggregation: Project holds independent Researchers and Datasets
        self.researchers = []
        self.datasets = []
        # Composition: Project owns its Experiments
        self.experiments = []

    def add_researcher(self, researcher):
        if researcher not in self.researchers:
            # Aggregation: Add existing Researcher to Project
            self.researchers.append(researcher)

    def add_dataset(self, dataset):
        if dataset not in self.datasets:
            # Aggregation: Add existing Dataset to Project
            self.datasets.append(dataset)

    def add_experiment(self, exp_name, model_name, researcher=None, dataset=None):
        # Object Interaction: Ensure linked Researcher and Dataset are in Project
        if researcher:
            self.add_researcher(researcher)
        if dataset:
            self.add_dataset(dataset)

        # Composition: Project creates and owns the Experiment
        experiment = Experiment(exp_name, model_name, researcher, dataset)
        self.experiments.append(experiment)
        return experiment

    def show_project_summary(self):
        print(f"===== Project: {self.project_name} =====")

        print("\nResearchers:")
        if not self.researchers:
            print("  None")
        else:
            for r in self.researchers:
                print(f"  - {r}")

        print("\nDatasets:")
        if not self.datasets:
            print("  None")
        else:
            for d in self.datasets:
                print(f"  - {d}")

        print("\nExperiments:")
        if not self.experiments:
            print("  None")
        else:
            for e in self.experiments:
                print(f"  - {e}")


# Test data
r1 = Researcher("Sokha Chan", "R01")
r2 = Researcher("Dara Meas", "R02")

d1 = Dataset("Customer Churn", "data/churn.csv", 15000)
d2 = Dataset("Sales History", "data/sales.csv", 42000)

project = DataScienceProject("Customer Retention AI")

# Aggregation: Add Researchers and Datasets to Project
project.add_researcher(r1)
project.add_researcher(r2)
project.add_dataset(d1)
project.add_dataset(d2)

# Composition & Object Interaction: Project creates Experiments using Researchers and Datasets
project.add_experiment("Churn Baseline", "Random Forest", r1, d1)
project.add_experiment("Sales Forecast", "XGBoost", r2, d2)

project.show_project_summary()
