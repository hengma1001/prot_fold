from dataclasses import dataclass
from pathlib import Path

import yaml
from esm.models.esmfold2 import (
    DNAInput,
    ESMFold2InputBuilder,
    LigandInput,
    Modification,
    ProteinInput,
    RNAInput,
    StructurePredictionInput,
)
from esm.utils.structure import input_builder
from transformers.models.esmfold2.modeling_esmfold2 import ESMFold2Model

from .utils import update_boltz_schema


@dataclass
class ESMFold2config:
    num_loops: int = 3
    num_sampling_steps: int = 50
    num_diffusion_samples: int = 1
    seed: int = 0


@dataclass
class ESMFold2_input:
    sequences: "list[ProteinInput | DNAInput | RNAInput | LigandInput]"


class ESMFold2Model_API(object):
    def __init__(self, config: ESMFold2config):
        # super().__init__(config)
        self.config = config

        self.model = ESMFold2Model.from_pretrained("biohub/ESMFold2").cuda().eval()

    def predict_structure(self, input_spi: StructurePredictionInput):

        result = ESMFold2InputBuilder().fold(self.model, input_spi, **self.config.__dict__)

        return result

    def predict_structure_from_file(self, input_yaml: Path):

        with open(input_yaml, "r") as f:
            schema = yaml.safe_load(f)

        schema = update_boltz_schema(schema)
        input_spi = StructurePredictionInput(**schema)

        return self.predict_structure(input_spi)
