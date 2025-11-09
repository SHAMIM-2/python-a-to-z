from PyPDF import PdfMerge
a = ["1.pdf","2.pdf"]
c = PdfMerge()
for x in a:
    c.a(x)
c.write("hgfd")
c.close()