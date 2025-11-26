import os
import subprocess
import fitz  # PyMuPDF
from PIL import Image
from .utils import get_file_size_kb, cleanup_temp_files

class PDFCompressor:
    """
    Smart PDF Compression with iterative approach
    Implements the algorithm as specified in Technical Design Document
    """
    
    def __init__(self, input_path, output_path, max_size_kb=100):
        self.input_path = input_path
        self.output_path = output_path
        self.max_size_kb = max_size_kb
        self.temp_files = []
        self.use_ghostscript = self._check_ghostscript()
    
    def _check_ghostscript(self):
        """Check if Ghostscript is available"""
        # Try different Ghostscript command names
        for cmd in ['gs', 'gswin64c', 'gswin32c']:
            try:
                subprocess.run([cmd, '--version'], check=True, capture_output=True)
                self.gs_command = cmd
                return True
            except (subprocess.CalledProcessError, FileNotFoundError):
                continue
        self.gs_command = None
        return False
    
    def compress(self):
        """
        Main compression method with iterative levels
        Returns: (success: bool, final_path: str, final_size_kb: float, level_used: str)
        """
        try:
            # Check initial size
            initial_size = get_file_size_kb(self.input_path)
            
            if initial_size <= self.max_size_kb:
                return True, self.input_path, initial_size, "none"
            
            # Use PyMuPDF fallback if Ghostscript not available
            if not self.use_ghostscript:
                return self._pymupdf_compress_smart()
            
            # Try each level, keep track of best result below target
            min_target = self.max_size_kb * 0.94
            max_target = self.max_size_kb
            best_below_target = None
            
            # Level 1: Ghostscript /ebook (150 DPI)
            result = self._level1_ebook()
            if result[0]:  # Perfect: within 94%-100%
                return result
            if result[2] > 0 and result[2] <= max_target:
                best_below_target = result
            
            # Level 2: Ghostscript /screen (120 DPI)
            result = self._level2_screen()
            if result[0]:
                return result
            if result[2] > 0 and result[2] <= max_target:
                if not best_below_target or result[2] > best_below_target[2]:
                    best_below_target = result
            
            # Level 3: Aggressive (96 DPI)
            result = self._level3_aggressive()
            if result[0]:
                return result
            if result[2] > 0 and result[2] <= max_target:
                if not best_below_target or result[2] > best_below_target[2]:
                    best_below_target = result
            
            # Level 4: Very low quality (72 DPI)
            result = self._level4_grayscale()
            if result[0]:
                return result
            if result[2] > 0 and result[2] <= max_target:
                if not best_below_target or result[2] > best_below_target[2]:
                    best_below_target = result
            
            # Level 5: Ultra-precise PyMuPDF
            result = self._level5_extreme()
            if result[0]:
                return result
            
            # If Level 5 couldn't reach minimum, use best result from previous levels
            if result[2] < min_target and best_below_target and best_below_target[2] >= min_target:
                return self._finalize_result(best_below_target)
            
            return result
            
        except Exception as e:
            raise Exception(f"Compression failed: {str(e)}")
        finally:
            self._cleanup()
    
    def _level1_ebook(self):
        """Level 1: Ghostscript /ebook profile (150 DPI) with JPEG quality 80"""
        temp_output = self.output_path.replace('.pdf', '_L1.pdf')
        self.temp_files.append(temp_output)
        
        try:
            cmd = [
                self.gs_command,
                '-sDEVICE=pdfwrite',
                '-dCompatibilityLevel=1.4',
                '-dPDFSETTINGS=/ebook',
                '-dColorImageResolution=150',
                '-dGrayImageResolution=150',
                '-dColorConversionStrategy=/LeaveColorUnchanged',
                '-dEncodeColorImages=true',
                '-dEncodeGrayImages=true',
                '-dJPEGQ=80',
                '-dNOPAUSE',
                '-dQUIET',
                '-dBATCH',
                f'-sOutputFile={temp_output}',
                self.input_path
            ]
            
            subprocess.run(cmd, check=True, capture_output=True)
            
            size_kb = get_file_size_kb(temp_output)
            min_target = self.max_size_kb * 0.94
            
            # Success only if within acceptable range (94%-100%)
            if min_target <= size_kb <= self.max_size_kb:
                os.rename(temp_output, self.output_path)
                return True, self.output_path, size_kb, "level1_ebook"
            
            return False, temp_output, size_kb, "level1_ebook"
            
        except Exception as e:
            return False, None, 0, f"level1_failed: {str(e)}"
    
    def _level2_screen(self):
        """Level 2: Medium quality (120 DPI) with JPEG quality 65"""
        temp_output = self.output_path.replace('.pdf', '_L2.pdf')
        self.temp_files.append(temp_output)
        
        try:
            cmd = [
                self.gs_command,
                '-sDEVICE=pdfwrite',
                '-dCompatibilityLevel=1.4',
                '-dPDFSETTINGS=/screen',
                '-dColorImageResolution=120',
                '-dGrayImageResolution=120',
                '-dColorConversionStrategy=/LeaveColorUnchanged',
                '-dEncodeColorImages=true',
                '-dEncodeGrayImages=true',
                '-dJPEGQ=65',
                '-dNOPAUSE',
                '-dQUIET',
                '-dBATCH',
                f'-sOutputFile={temp_output}',
                self.input_path
            ]
            
            subprocess.run(cmd, check=True, capture_output=True)
            
            size_kb = get_file_size_kb(temp_output)
            min_target = self.max_size_kb * 0.94
            
            if min_target <= size_kb <= self.max_size_kb:
                os.rename(temp_output, self.output_path)
                return True, self.output_path, size_kb, "level2_screen"
            
            return False, temp_output, size_kb, "level2_screen"
            
        except Exception as e:
            return False, None, 0, f"level2_failed: {str(e)}"
    
    def _level3_aggressive(self):
        """Level 3: Lower quality (96 DPI) with JPEG quality 50"""
        temp_output = self.output_path.replace('.pdf', '_L3.pdf')
        self.temp_files.append(temp_output)
        
        try:
            cmd = [
                self.gs_command,
                '-sDEVICE=pdfwrite',
                '-dCompatibilityLevel=1.4',
                '-dPDFSETTINGS=/screen',
                '-dColorImageResolution=96',
                '-dGrayImageResolution=96',
                '-dMonoImageResolution=300',
                '-dColorConversionStrategy=/LeaveColorUnchanged',
                '-dEncodeColorImages=true',
                '-dEncodeGrayImages=true',
                '-dJPEGQ=50',
                '-dDownsampleColorImages=true',
                '-dDownsampleGrayImages=true',
                '-dDownsampleMonoImages=true',
                '-dNOPAUSE',
                '-dQUIET',
                '-dBATCH',
                f'-sOutputFile={temp_output}',
                self.input_path
            ]
            
            subprocess.run(cmd, check=True, capture_output=True)
            
            size_kb = get_file_size_kb(temp_output)
            min_target = self.max_size_kb * 0.94
            
            if min_target <= size_kb <= self.max_size_kb:
                os.rename(temp_output, self.output_path)
                return True, self.output_path, size_kb, "level3_aggressive"
            
            return False, temp_output, size_kb, "level3_aggressive"
            
        except Exception as e:
            return False, None, 0, f"level3_failed: {str(e)}"
    
    def _level4_grayscale(self):
        """Level 4: Very low quality (72 DPI) with JPEG quality 35"""
        temp_output = self.output_path.replace('.pdf', '_L4.pdf')
        self.temp_files.append(temp_output)
        
        try:
            cmd = [
                self.gs_command,
                '-sDEVICE=pdfwrite',
                '-dCompatibilityLevel=1.4',
                '-dPDFSETTINGS=/screen',
                '-dColorImageResolution=72',
                '-dGrayImageResolution=72',
                '-dMonoImageResolution=200',
                '-dColorConversionStrategy=/LeaveColorUnchanged',
                '-dEncodeColorImages=true',
                '-dEncodeGrayImages=true',
                '-dJPEGQ=35',
                '-dDownsampleColorImages=true',
                '-dDownsampleGrayImages=true',
                '-dDownsampleMonoImages=true',
                '-dAutoFilterColorImages=false',
                '-dAutoFilterGrayImages=false',
                '-dColorImageFilter=/DCTEncode',
                '-dGrayImageFilter=/DCTEncode',
                '-dNOPAUSE',
                '-dQUIET',
                '-dBATCH',
                f'-sOutputFile={temp_output}',
                self.input_path
            ]
            
            subprocess.run(cmd, check=True, capture_output=True)
            
            size_kb = get_file_size_kb(temp_output)
            min_target = self.max_size_kb * 0.94
            
            if min_target <= size_kb <= self.max_size_kb:
                os.rename(temp_output, self.output_path)
                return True, self.output_path, size_kb, "level4_grayscale"
            
            return False, temp_output, size_kb, "level4_grayscale"
            
        except Exception as e:
            return False, None, 0, f"level4_failed: {str(e)}"
    
    def _finalize_result(self, result):
        """Finalize a result by renaming temp file to output"""
        success, temp_path, size_kb, level = result
        if temp_path and os.path.exists(temp_path):
            if os.path.exists(self.output_path):
                os.remove(self.output_path)
            os.rename(temp_path, self.output_path)
            return True, self.output_path, size_kb, level
        return result
    
    def _level5_extreme(self):
        """Level 5: Ultra-precise compression using binary search algorithm"""
        try:
            doc = fitz.open(self.input_path)
            
            # Target range: min_target to max_target (NEVER exceed max_target)
            min_target = self.max_size_kb * 0.94  # 94% of target
            max_target = self.max_size_kb  # NEVER exceed this
            
            # Phase 1: Adaptive sampling based on target size
            # For very large targets, need scales > 1.0
            initial_size = get_file_size_kb(self.input_path)
            ratio = self.max_size_kb / initial_size
            
            # Generate adaptive scale list
            if ratio > 0.8:  # Target is > 80% of original
                sample_scales = [1.2, 1.15, 1.1, 1.05, 1.0, 0.95, 0.90, 0.85, 0.80]
            elif ratio > 0.5:  # Target is 50%-80% of original
                sample_scales = [
                    1.0, 0.98, 0.95, 0.92, 0.90, 0.88, 0.85, 0.82, 0.80,
                    0.78, 0.75, 0.72, 0.70, 0.68, 0.65, 0.62, 0.60
                ]
            else:  # Target is < 50% of original
                sample_scales = [
                    1.0, 0.95, 0.90, 0.85, 0.80, 0.75, 0.70, 0.68, 0.65,
                    0.62, 0.60, 0.58, 0.55, 0.52, 0.50, 0.48, 0.45, 0.42,
                    0.40, 0.38, 0.35, 0.32, 0.30, 0.28, 0.25, 0.22, 0.20
                ]
            sample_results = []
            level5_temp_files = []  # Track temp files for Level 5 only
            perfect_match = None
            
            for scale in sample_scales:
                quality = max(20, min(85, int(scale * 100)))
                size_kb = self._test_scale(doc, scale, quality)
                temp_path = self.temp_files[-1]  # Get the file just created
                level5_temp_files.append(temp_path)
                sample_results.append({"scale": scale, "quality": quality, "size": size_kb, "path": temp_path})
                
                # Check if perfect match
                if min_target <= size_kb <= max_target:
                    if not perfect_match or abs(size_kb - max_target) < abs(perfect_match["size"] - max_target):
                        perfect_match = {"scale": scale, "quality": quality, "size": size_kb, "path": temp_path}
            
            # If found perfect match in sampling, return it
            if perfect_match:
                doc.close()
                return self._save_result(perfect_match)
            
            # Phase 2: Find best match from samples or interpolate
            result = self._find_best_match(doc, sample_results, level5_temp_files, min_target, max_target)
            doc.close()
            return self._save_result(result)
            
        except Exception as e:
            if 'doc' in locals():
                doc.close()
            return False, None, 0, f"level5_failed: {str(e)}"
    
    def _test_scale(self, doc, scale, quality):
        """Test a specific scale and return resulting size"""
        temp_output = self.output_path.replace('.pdf', f'_test_s{int(scale*1000)}.pdf')
        self.temp_files.append(temp_output)
        
        writer = fitz.open()
        
        for page_num in range(len(doc)):
            page = doc[page_num]
            mat = fitz.Matrix(scale, scale)
            pix = page.get_pixmap(matrix=mat, alpha=False)
            
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            
            import io
            img_bytes = io.BytesIO()
            img.save(img_bytes, format='JPEG', quality=quality, optimize=True)
            img_bytes.seek(0)
            
            new_page = writer.new_page(width=page.rect.width, height=page.rect.height)
            new_page.insert_image(new_page.rect, stream=img_bytes.getvalue())
        
        writer.save(temp_output, garbage=4, deflate=True, clean=True)
        writer.close()
        
        return get_file_size_kb(temp_output)
    
    def _find_best_match(self, doc, sample_results, level5_temp_files, min_target, max_target):
        """Find best match using interpolation or closest result"""
        # Sort by size descending
        sorted_results = sorted(sample_results, key=lambda x: x["size"], reverse=True)
        
        # Find results above and below target range
        above_range = [r for r in sorted_results if r["size"] > max_target]
        in_range = [r for r in sorted_results if min_target <= r["size"] <= max_target]
        below_range = [r for r in sorted_results if r["size"] < min_target]
        
        # Priority 1: Result in range, closest to max_target
        if in_range:
            best = max(in_range, key=lambda x: x["size"])
            return {"path": best["path"], **best}
        
        # Priority 2: Interpolate between above and below
        if above_range and below_range:
            # Find the pair that brackets the target most closely
            above = min(above_range, key=lambda x: x["size"])  # Smallest above
            below = max(below_range, key=lambda x: x["size"])  # Largest below
            
            # Linear interpolation to estimate scale
            size_diff = above["size"] - below["size"]
            target_diff = max_target - below["size"]
            scale_diff = above["scale"] - below["scale"]
            
            if size_diff > 0:
                estimated_scale = below["scale"] + (scale_diff * target_diff / size_diff)
                estimated_scale = min(1.0, max(0.2, estimated_scale))  # Clamp
                
                # Test the interpolated scale
                quality = max(20, min(85, int(estimated_scale * 100)))
                size_kb = self._test_scale(doc, estimated_scale, quality)
                
                if size_kb <= max_target:
                    return {
                        "path": self.temp_files[-1],
                        "scale": estimated_scale,
                        "quality": quality,
                        "size": size_kb
                    }
        
        # Priority 3: Closest result below max_target (safer than exceeding)
        below_max = [r for r in sorted_results if r["size"] <= max_target]
        if below_max:
            best = max(below_max, key=lambda x: x["size"])
            return {"path": best["path"], **best}
        
        # Fallback: smallest result
        smallest = sorted_results[-1]
        return {"path": smallest["path"], **smallest}
    
    def _save_result(self, result):
        """Save the final result"""
        if result and result["path"] and os.path.exists(result["path"]):
            if os.path.exists(self.output_path):
                os.remove(self.output_path)
            os.rename(result["path"], self.output_path)
            return True, self.output_path, result["size"], f"level5_precise_s{int(result['scale']*100)}"
        return False, None, 0, "level5_no_result"
    
    def _pymupdf_compress_smart(self):
        """Smart PyMuPDF compression that stops at optimal level"""
        try:
            doc = fitz.open(self.input_path)
            initial_size = get_file_size_kb(self.input_path)
            
            # Try different compression levels
            compression_levels = [
                {"scale": 1.0, "quality": 75, "level": "level1_high"},
                {"scale": 0.8, "quality": 65, "level": "level2_medium"},
                {"scale": 0.65, "quality": 50, "level": "level3_low"},
                {"scale": 0.5, "quality": 40, "level": "level4_verylow"},
                {"scale": 0.4, "quality": 30, "level": "level5_extreme"}
            ]
            
            best_result = None
            tolerance = self.max_size_kb * 0.05  # 5% tolerance
            
            for config in compression_levels:
                temp_output = self.output_path.replace('.pdf', f'_{config["level"]}.pdf')
                self.temp_files.append(temp_output)
                
                writer = fitz.open()
                
                for page_num in range(len(doc)):
                    page = doc[page_num]
                    
                    # Render page as image with scaling
                    mat = fitz.Matrix(config["scale"], config["scale"])
                    pix = page.get_pixmap(matrix=mat, alpha=False)
                    
                    # Create a temporary image to apply JPEG compression
                    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                    
                    # Save as JPEG with quality setting
                    import io
                    img_bytes = io.BytesIO()
                    img.save(img_bytes, format='JPEG', quality=config["quality"], optimize=True)
                    img_bytes.seek(0)
                    
                    # Insert compressed image into new PDF
                    new_page = writer.new_page(width=page.rect.width, height=page.rect.height)
                    new_page.insert_image(new_page.rect, stream=img_bytes.getvalue())
                
                # Save with compression
                writer.save(temp_output, garbage=4, deflate=True, clean=True)
                writer.close()
                
                size_kb = get_file_size_kb(temp_output)
                
                # If meets target exactly, use it
                if size_kb <= self.max_size_kb:
                    if os.path.exists(self.output_path):
                        os.remove(self.output_path)
                    os.rename(temp_output, self.output_path)
                    doc.close()
                    return True, self.output_path, size_kb, config["level"]
                
                # Track best result (closest to target without going under)
                if not best_result or (size_kb > best_result[2] and size_kb <= self.max_size_kb + tolerance):
                    best_result = (temp_output, size_kb, config["level"])
            
            # If we have a best result that's close to target, use it
            doc.close()
            if best_result and best_result[1] <= self.max_size_kb + tolerance:
                if os.path.exists(self.output_path):
                    os.remove(self.output_path)
                os.rename(best_result[0], self.output_path)
                return True, self.output_path, best_result[1], best_result[2]
            
            # Otherwise use the last (most compressed) result
            if os.path.exists(self.output_path):
                os.remove(self.output_path)
            os.rename(temp_output, self.output_path)
            return True, self.output_path, size_kb, config["level"]
            
        except Exception as e:
            if 'doc' in locals():
                doc.close()
            raise Exception(f"PyMuPDF compression failed: {str(e)}")
    
    def _cleanup(self):
        """Clean up temporary files"""
        cleanup_temp_files(*self.temp_files)


class ImageCompressor:
    """Image compression utility"""
    
    @staticmethod
    def compress(input_path, output_path, quality=60, max_width=800):
        """
        Compress image with quality and size constraints
        Args:
            input_path: Path to input image
            output_path: Path to save compressed image
            quality: JPEG quality (0-100)
            max_width: Maximum width in pixels
        Returns:
            (success: bool, output_path: str, size_kb: float)
        """
        try:
            # Validate input file exists
            if not os.path.exists(input_path):
                raise Exception(f"Input file not found: {input_path}")
            
            # Open and process image
            img = Image.open(input_path)
            
            # Convert RGBA/LA/P to RGB
            if img.mode in ('RGBA', 'LA', 'P'):
                # Create white background
                background = Image.new('RGB', img.size, (255, 255, 255))
                
                # Convert palette mode to RGBA first
                if img.mode == 'P':
                    img = img.convert('RGBA')
                
                # Paste image on white background
                if img.mode in ('RGBA', 'LA'):
                    background.paste(img, mask=img.split()[-1])  # Use alpha channel as mask
                else:
                    background.paste(img)
                
                img = background
            elif img.mode != 'RGB':
                # Convert any other mode to RGB
                img = img.convert('RGB')
            
            # Resize if width exceeds max_width
            if img.width > max_width:
                ratio = max_width / img.width
                new_height = int(img.height * ratio)
                img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
            
            # Save with compression
            img.save(output_path, 'JPEG', quality=quality, optimize=True)
            img.close()
            
            # Verify output file was created
            if not os.path.exists(output_path):
                raise Exception(f"Failed to create output file: {output_path}")
            
            size_kb = get_file_size_kb(output_path)
            return True, output_path, size_kb
            
        except Exception as e:
            # Clean up on error
            if 'img' in locals():
                try:
                    img.close()
                except:
                    pass
            
            # Clean up partial output
            if os.path.exists(output_path):
                try:
                    os.remove(output_path)
                except:
                    pass
            
            return False, None, 0
