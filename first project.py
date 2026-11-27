#first project:

from PyPDF2 import PdfMerger

All_PDF = ["/Users/narif/Downloads/বাংলা ১ম পত্র পদ্য সোনার তরী.pdf","/Users/narif/Downloads/Art_of_Networking_Tuhin.pdf"]
a = PdfMerger()
for Bangla_ict_pdf in All_PDF:
    a.append(Bangla_ict_pdf)
a.write("nasif.pdf")
a.close()

from PyPDF2 import PdfMerger
Pdfs = ["/Users/narif/Downloads/Art_of_Networking_Tuhin.pdf","/Users/narif/Downloads/Art_of_Networking_Tuhin.pdf"]

P = PdfMerger()
for New_Pdf in Pdfs:
    P.append(New_Pdf)
P.write("New_nasif_file.pdf")
P.close()


from PyPDF2 import PdfMerger

Pdf_list = ["/Users/narif/Downloads/বাংলা ১ম পত্র পদ্য সোনার তরী.pdf","/Users/narif/Downloads/Art_of_Networking_Tuhin.pdf"]

ob = PdfMerger()

for b in Pdf_list:
    ob.append(b)

ob.write("second.pdf")
ob.close()
