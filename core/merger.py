import PyPDF2
from .utils import get_file_size_kb

class PDFMerger:
    """PDF Merge utility using PyPDF2"""
    
    @staticmethod
    def merge(input_paths, output_path):
        """
        Merge multiple PDF files into one
        Args:
            input_paths: List of PDF file paths to merge
            output_path: Output path for merged PDF
        Returns:
            (success: bool, output_path: str, size_kb: float, page_count: int)
        """
        try:
            merger = PyPDF2.PdfMerger()
            
            for pdf_path in input_paths:
                merger.append(pdf_path)
            
            merger.write(output_path)
            merger.close()
            
            # Get result info
            size_kb = get_file_size_kb(output_path)
            
            # Count pages
            with open(output_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                page_count = len(reader.pages)
            
            return True, output_path, size_kb, page_count
            
        except Exception as e:
            raise Exception(f"PDF merge failed: {str(e)}")
    
    @staticmethod
    def split(input_path, output_dir, pages=None):
        """
        Split PDF into multiple files
        Args:
            input_path: Input PDF path
            output_dir: Directory to save split PDFs
            pages: List of page ranges [(start, end), ...] or None for all pages
        Returns:
            List of output file paths
        """
        try:
            with open(input_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                total_pages = len(reader.pages)
                
                if pages is None:
                    # Split every page
                    pages = [(i, i) for i in range(total_pages)]
                
                output_files = []
                
                for idx, (start, end) in enumerate(pages):
                    writer = PyPDF2.PdfWriter()
                    
                    for page_num in range(start, min(end + 1, total_pages)):
                        writer.add_page(reader.pages[page_num])
                    
                    output_path = f"{output_dir}/split_{idx + 1}.pdf"
                    with open(output_path, 'wb') as output_file:
                        writer.write(output_file)
                    
                    output_files.append(output_path)
                
                return True, output_files
                
        except Exception as e:
            raise Exception(f"PDF split failed: {str(e)}")
