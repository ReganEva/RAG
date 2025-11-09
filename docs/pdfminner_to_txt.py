from pdfminer.high_level import extract_text

text = extract_text("728185_RPL_PX_Reference_Validation_Platform_UG_Rev2p0.pdf", page_numbers=[1])
print(text)
