# read version from installed package
from importlib.metadata import version
__version__ = version("openfda_drug_label")
from .drug import Drug
from .shelf import Shelf
from .api import Drug_Label_Client
from .openfda_drug_label import make_drug, make_shelf

__all__ = ['Drug', 'Shelf', 'DrugLabelAPI', 'make_drugs', '__version__']