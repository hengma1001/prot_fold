import sys

sys.path.append("/homes/heng.ma/Research/pkgs/prot_fold/src")

from prot_fold.esmfold2 import ESMFold2config, ESMFold2Model_API

esmfold2_model = ESMFold2Model_API(ESMFold2config())
result = esmfold2_model.predict_structure_from_file("./lig.yml")

print(f"pLDDT mean: {float(result.plddt.mean()):.3f}, pTM: {float(result.ptm):.3f}, ipTM: {float(result.iptm):.3f}")

with open("test.cif", "w") as f:
    f.write(result.complex.to_mmcif())
