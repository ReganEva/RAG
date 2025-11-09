import pymupdf

doc = pymupdf.open("test.pdf")
for page in doc: # iterate the document pages
  text = page.get_text() # get plain text encoded as UTF-8
  print(text)

  