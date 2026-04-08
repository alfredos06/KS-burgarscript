from pypdf import PdfReader
import csv
from pyexcel_ods3 import save_data
import sys
from collections import OrderedDict


if __name__ == "__main__":
  pdfname = sys.argv[1]
  sheetname = sys.argv[2]

data = OrderedDict()

save_data(sheetname, data)

reader = PdfReader(pdfname)

page = reader.pages[1]

extract = page.extract_text()


sheet = []

lineextract = extract.replace("\xa0", "").split('\n')
del lineextract[:2]
del lineextract[-1]


for strings in lineextract:
    stringlist = strings.split(" ")
    countcostlist = stringlist[-3:]
    countcostlist.insert(0, " ".join(stringlist[:-3]))
    sheet.append(countcostlist)
print(sheet)

data.update({"Sheet 1": sheet})

save_data(sheetname, data)