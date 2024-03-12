"""
Generate performance graphs.
"""

import argparse
import matplotlib.pyplot as plt
from typing import Tuple, List
import os
import re

# =========== Variables =========== #
VARIABLES = {
    "l1_associativity" : [1, 2, 4, 8, 16, 32],
    "l1d_size" : [32, 64, 128, 256, 512, 1024],
    "l1i_size" : [32, 64, 128, 256, 512, 1024],
    "l2_size" : [128, 256, 512, 1024, 2048, 5096] 
}

class Graph:
    def __init__(self, path: str) -> None:
        self.path = path
        self.domain = []
        self.range = []
        self.labels = []
    
    def add_domain(self, domain: Tuple[str]) -> None:
        self.domain_name, self.domain_units = domain[0], domain[1]
    
    def add_range(self, range: Tuple[str]) -> None:
        self.range_name, self.range_units = range[0], range[1]

    def add_label(self, label: str) -> None:
        self.labels.append(label)
        self.range.append([])

    def add_data(self, x: int, y: List[int]) -> None:
        self.domain.append(x)
        for i in range(len(self.labels)): 
            self.range[i].append(y[i])

    def generate_graph(self) -> None:
        plt.figure(figsize=(15, 10))
        for i in range(len(self.range)):
            plt.plot(self.domain, self.range[i], label=self.labels[i] if self.labels else None)
        plt.xlabel(f"{VARIABLES[self.domain_name][0]} ({self.domain_units})")
        plt.ylabel(f"{self.range_name} ({self.range_units})")
        plt.gca().set_xticks(self.domain)
        plt.title(f"{VARIABLES[self.domain_name][0]} against {self.range_name}")
        plt.legend()
        plt.savefig(f"{self.path}{self.domain_name}_vs_{self.range_name}".lower())
        plt.close()

def create_graph_drivers(outpath: str, variable: str, units: str) -> Tuple[Graph]:
    """
    Create graphs comparing the hitrate of caches and Average Memory Access Time over a domain variable
    """    
    # Create the output directory if it doesn't exist
    if not os.path.exists(outpath):
        os.makedirs(outpath)

    AMAT_graph = Graph(outpath)
    AMAT_graph.add_domain((variable, units))
    AMAT_graph.add_range(("Average Memory Access Time", "cycles"))
    AMAT_graph.add_label("AMAT")

    Hitrate_graph = Graph(outpath)
    Hitrate_graph.add_domain((variable, units))
    Hitrate_graph.add_range(("Hitrate", "%"))
    Hitrate_graph.add_label("Instruction Hit Rate")
    Hitrate_graph.add_label("Data Hit Rate")
    if part_number == 5: Hitrate_graph.add_label("L2 Hit Rate")

    return AMAT_graph, Hitrate_graph

def get_seconds() -> float:
    """
    GREP the m5out folder for total simSeconds.
    """
    with open("gem5out/stats.txt", "r") as f: 
        line = f.getline()
        while not re.search('simSeconds', line):
            line = f.getline()
    seconds = re.search("[0-9]+.[0-9]+", line)
    return float(seconds)


def main(options: argparse.Namespace) -> None:

    base_cmd = "gem5.opt part{options.part_number}.py"
    graph = Graph("test.png")

    if options.part_number in [1, 2]:
        for assoc in ASSOCS:
            os.system(f"{base_cmd} --associativity {assoc}")
            time = get_seconds()
    else:
        dep_var = input(f"\nWhat variable (l1d_size, l1i_size, or l2_size): ")
        for variable in VARIABLES[dep_var]:
            os.system(f"{base_cmd} --{dep_var} {variable}")
            time = get_seconds()
    


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description = 'Data visualization module')
    parser.add_argument("part_number", type=int, help="Generate graphs for a specific part. (Either 3 or 4)")
    options = parser.parse_args()
    
    if options.part_number not in [1, 2, 4]:
        raise ValueError("Part Number must be either 1, 2, or 4")

    main(options)