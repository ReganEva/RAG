from markitdown import MarkItDown  
  
md = MarkItDown()  
result = md.convert("test.pdf")  
print(result.markdown)

