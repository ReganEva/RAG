#!/usr/bin/env python3
import argparse
from pypdf import PdfReader, PdfWriter
from typing import List


def save_specified_pages(input_pdf_path: str, output_pdf_path: str, page_numbers: List[int]):
    """
    Extracts specific pages from a PDF and saves them to a new file.
    Note: Page numbers are 1-based (e.g., 1, 2, 3...).
    """
    
    writer = PdfWriter()
    try:
        reader = PdfReader(input_pdf_path)
        total_pages = len(reader.pages)
        valid_pages_found = set() # Use a set to avoid duplicate page processing

        for page_num in page_numbers:
            if not isinstance(page_num, int) or page_num <= 0:
                print(f"Warning: Invalid page number '{page_num}'. Must be a positive integer. Skipping.")
                continue
                
            if page_num > total_pages:
                print(f"Warning: Page {page_num} is out of range. PDF only has {total_pages} pages. Skipping.")
                continue

            if page_num in valid_pages_found:
                # Already added this page (e.g., from a '1,1-3' input)
                continue

            # Convert 1-based page number to 0-based index
            zero_based_index = page_num - 1
            writer.add_page(reader.pages[zero_based_index])
            valid_pages_found.add(page_num)

        if valid_pages_found:
            with open(output_pdf_path, "wb") as output_file:
                writer.write(output_file)
            print(f"\nSuccessfully saved {len(valid_pages_found)} pages to: {output_pdf_path}")
        else:
            print("\nNo valid pages were found or specified. No output file created.")

    except FileNotFoundError:
        print(f"Error: The file '{input_pdf_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


def parse_page_numbers(page_arg: str, parser: argparse.ArgumentParser) -> List[int]:
    """Parses a mixed-format page number string (e.g., '1,3,5-7') into a list of ints."""
    
    # Use a set to automatically handle duplicates (e.g., "1,1-3")
    pages_set = set()
    
    # Split the main string by commas first
    parts = page_arg.split(',')
    
    try:
        for part in parts:
            part = part.strip() # Remove whitespace
            if not part:
                continue # Skip empty parts (e.g., '1,,2')

            # Check if this part is a range (e.g., "5-7")
            if '-' in part:
                range_parts = part.split('-')
                if len(range_parts) != 2:
                    parser.error(f"Argument 'page_numbers': Invalid range format. Expected 'start-end', got '{part}'.")
                
                start_str, end_str = range_parts[0].strip(), range_parts[1].strip()
                
                # Check for empty strings from split (e.g. "5-")
                if not start_str or not end_str:
                     parser.error(f"Argument 'page_numbers': Invalid range. Missing start or end. Got '{part}'.")

                start = int(start_str)
                end = int(end_str)
                
                if start <= 0 or end <= 0:
                    parser.error(f"Argument 'page_numbers': Page numbers in range must be positive. Got '{part}'.")
                if start > end:
                    parser.error(f"Argument 'page_numbers': Start page ({start}) must be less than or equal to end page ({end}).")
                    
                # Add all numbers in the range to the set
                for i in range(start, end + 1):
                    pages_set.add(i)
            
            # This part is a single number (e.g., "1" or "3")
            else:
                page_num = int(part)
                if page_num <= 0:
                     parser.error(f"Argument 'page_numbers': Page numbers must be positive. Got '{page_num}'.")
                pages_set.add(page_num)

    except ValueError:
         # This will catch int() failures on inputs like "1-a" or "b"
         parser.error(f"Argument 'page_numbers': Invalid format. All pages must be integers or ranges. Failed on '{part}'.")
    except Exception as e:
         # Catch any other unexpected parsing errors
         parser.error(f"An error occurred parsing '{part}': {e}")


    if not pages_set:
        parser.error(f"Argument 'page_numbers': No valid pages found in argument '{page_arg}'.")
        
    # Return a sorted list for consistent order
    return sorted(list(pages_set))


def main():
    """
    Main function to parse command-line arguments and call the extractor.
    """
    parser = argparse.ArgumentParser(
        description="Extract specific pages from a PDF file.",
        # Updated examples to show all formats
        epilog="""Examples:
  python extract_pages.py my_doc.pdf new_doc.pdf 1,3,5
  python extract_pages.py my_doc.pdf new_doc.pdf 2-6
  python extract_pages.py my_doc.pdf new_doc.pdf 1,3,5-7,10
""",
        # Use RawTextHelpFormatter to keep newlines in epilog
        formatter_class=argparse.RawTextHelpFormatter
    )
    
    parser.add_argument(
        "input_pdf", 
        help="The path to the source PDF file."
    )
    
    parser.add_argument(
        "output_pdf", 
        help="The path to save the new PDF file."
    )
    
    # Updated help text for the argument
    parser.add_argument(
        "page_numbers",
        type=str,
        help="The page numbers to extract. Use a comma-separated list, ranges, or a mix (e.g., '1,3,5-7')."
    )

    args = parser.parse_args()

    # Call our parsing function
    try:
        pages_list = parse_page_numbers(args.page_numbers, parser)
    except Exception:
        # parser.error() automatically exits, but this is a safeguard
        parser.exit(1)

    # Call the save function with the fully parsed list
    save_specified_pages(
        args.input_pdf, 
        args.output_pdf, 
        pages_list
    )


if __name__ == "__main__":
    main()