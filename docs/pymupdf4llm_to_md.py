import pymupdf4llm
import os
import argparse

def main():
    # Set up command line argument parser
    parser = argparse.ArgumentParser(
        description='Convert PDF to Markdown using pymupdf4llm',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python pymupdf4llm_to_md.py                           # Uses default input and output
  python pymupdf4llm_to_md.py -i input.pdf              # Specify input only
  python pymupdf4llm_to_md.py -i input.pdf -o output.md # Specify both input and output
  python pymupdf4llm_to_md.py --input input.pdf --output output.md
        '''
    )
    
    parser.add_argument(
        '-i', '--input',
        dest='input_file',
        help='Path to the input PDF file (default: docs/test1.pdf)',
        default='docs/test1.pdf'
    )
    
    parser.add_argument(
        '-o', '--output',
        dest='output_file',
        help='Path to the output markdown file (default: same as input with .md extension)',
        default='docs/test1.md'
    )
    
    args = parser.parse_args()
    
    # Get input file path
    pdf_path = args.input_file
    
    # Check if input file exists
    if not os.path.exists(pdf_path):
        print(f"Error: Input file '{pdf_path}' not found.")
        return 1
    
    # Determine output file path
    if args.output_file:
        output_path = args.output_file
    else:
        # Generate output filename based on input PDF
        output_filename = os.path.splitext(os.path.basename(pdf_path))[0] + ".md"
        output_dir = os.path.dirname(pdf_path) if os.path.dirname(pdf_path) else '.'
        output_path = os.path.join(output_dir, output_filename)
    
    print(f"Converting: {pdf_path}")
    
    # Convert PDF to markdown
    md_text = pymupdf4llm.to_markdown(pdf_path)
    
    # Save to markdown file
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(md_text)
    
    print(f"✓ Markdown saved to: {output_path}")
    print(f"✓ File size: {len(md_text)} characters")
    return 0

if __name__ == "__main__":
    exit(main())

