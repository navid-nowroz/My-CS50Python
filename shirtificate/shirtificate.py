from fpdf import FPDF


def main():
    pdf = PDF()
    pdf.Heading("\"CS50 Shirtificate\"")
    pdf.inspng("shirtificate.png", x=15, y=35, w=175, h=230)
    pdf.insname(input("Name: "))
    pdf.output("shirtificate.pdf")




class PDF():
    def __init__(self):
        self.pdf = FPDF()
        self.pdf.add_page()

    def Heading(self, Heading="Hello World!", font="helvetica",
                 type="B", size=25
                 ):
        self.pdf.set_font(font, type, size)
        self.pdf.cell(center=True, text=Heading)

    def inspng(self, pngfile, x=1, y=1, w=50, h=90):
        self.pdf.image(pngfile, x=x, y=y, w=w, h=h, keep_aspect_ratio=True)

    def insname(self, name):
        self.pdf.set_font("helvetica", size=25, style="BI")
        self.pdf.set_text_color(255, 255, 255)
        self.pdf.text(x=50, y=140, text=name+" took Cs50")

    def output(self, file):
        self.pdf.output(file)


if __name__ == "__main__":
    main()
