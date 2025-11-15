"""
Ideogram Wrapper
Author: Flowese
Version: 0.0.3
Date: 2025-11-15
Description: Generates images from Ideogram API using textual prompts.

Changelog v0.0.3:
- Fixed invalid date (Feb 30 doesn't exist)
- Fixed logging inconsistency (error logs now work without enable_logging)
- Fixed variable scope bug in download_images
- Added request timeouts to prevent hangs
- Added input validation for aspect_ratio
- Added response structure validation
- Added timeout feedback and proper error handling
- Added file naming to prevent overwrites
- Added type hints for better code clarity
- Added return values for success/failure tracking
- Improved error recovery and logging
- Made polling interval configurable
- Added session cookie validation
"""

import os
import re
import requests
import shutil
import logging
from time import sleep
from datetime import datetime, timedelta
from typing import Optional, Dict, List, Tuple, Any

class IdeogramWrapper:
    """Wrapper for Ideogram API to generate images from text prompts."""

    BASE_URL = "https://ideogram.ai/api/images"
    VALID_ASPECT_RATIOS = ["square", "portrait", "landscape", "16:9", "4:3", "3:2", "1:1"]
    DEFAULT_REQUEST_TIMEOUT = 30  # seconds
    DEFAULT_POLL_INTERVAL = 1  # seconds
    DEFAULT_MAX_WAIT_TIME = 5  # minutes

    def __init__(
        self,
        session_cookie_token: str,
        prompt: str,
        user_id: str = "-xnquyqCVSFOYTomOeUchbw",
        channel_id: str = "LbF4xfurTryl5MUEZ73bDw",
        aspect_ratio: str = "square",
        output_dir: str = "images",
        enable_logging: bool = False,
        request_timeout: int = DEFAULT_REQUEST_TIMEOUT,
        poll_interval: float = DEFAULT_POLL_INTERVAL,
        max_wait_minutes: int = DEFAULT_MAX_WAIT_TIME
    ):
        """
        Initialize the Ideogram Wrapper.

        Args:
            session_cookie_token: Authentication token from session cookie
            prompt: Text prompt for image generation
            user_id: User identifier
            channel_id: Channel identifier
            aspect_ratio: Image aspect ratio (square, portrait, landscape, etc.)
            output_dir: Directory to save generated images
            enable_logging: Enable INFO level logging
            request_timeout: Timeout for HTTP requests in seconds
            poll_interval: Interval between status checks in seconds
            max_wait_minutes: Maximum time to wait for generation in minutes

        Raises:
            ValueError: If required parameters are invalid
        """
        # Validate required parameters
        if not session_cookie_token or not isinstance(session_cookie_token, str):
            raise ValueError("Session cookie token must be a non-empty string.")
        if not prompt or not isinstance(prompt, str):
            raise ValueError("Prompt must be a non-empty string.")

        # Validate aspect ratio
        if aspect_ratio not in self.VALID_ASPECT_RATIOS:
            raise ValueError(
                f"Invalid aspect_ratio '{aspect_ratio}'. "
                f"Must be one of: {', '.join(self.VALID_ASPECT_RATIOS)}"
            )

        self.user_id = user_id
        self.channel_id = channel_id
        self.session_cookie_token = session_cookie_token
        self.prompt = prompt
        self.aspect_ratio = aspect_ratio
        self.output_dir = output_dir
        self.enable_logging = enable_logging
        self.request_timeout = request_timeout
        self.poll_interval = poll_interval
        self.max_wait_minutes = max_wait_minutes

        # Configure logging
        self._setup_logging()

        if self.enable_logging:
            logging.info("IdeogramWrapper initialized successfully.")

    def _setup_logging(self) -> None:
        """Configure logging based on enable_logging setting."""
        if self.enable_logging:
            logging.basicConfig(
                format='[%(asctime)s] [%(levelname)s]: %(message)s',
                level=logging.INFO,
                datefmt='%H:%M:%S',
                force=True  # Override existing config
            )
        else:
            # Configure to only show warnings and errors
            logging.basicConfig(
                format='[%(asctime)s] [%(levelname)s]: %(message)s',
                level=logging.WARNING,
                datefmt='%H:%M:%S',
                force=True
            )

    def _log_info(self, message: str) -> None:
        """Log info message only if logging is enabled."""
        if self.enable_logging:
            logging.info(message)

    def fetch_generation_metadata(self, request_id: str) -> Optional[Dict[str, Any]]:
        """
        Fetch metadata for a generation request.

        Args:
            request_id: The request ID to fetch metadata for

        Returns:
            Dictionary containing metadata if successful and ready, None otherwise
        """
        url = f"{self.BASE_URL}/retrieve_metadata_request_id/{request_id}"
        headers, cookies = self._get_request_params()

        try:
            response = requests.get(
                url,
                headers=headers,
                cookies=cookies,
                timeout=self.request_timeout
            )
            response.raise_for_status()

            data = response.json()

            # Validate response structure
            if not isinstance(data, dict):
                logging.warning("Unexpected response format: expected dict")
                return None

            # Check if generation is complete (resolution indicates ready state)
            # Note: 1024 is the expected resolution for completed generations
            if data.get("resolution") == 1024:
                self._log_info("Image data received successfully.")
                return data

            return None

        except requests.Timeout:
            logging.error(f"Timeout while fetching metadata for request {request_id}")
        except requests.RequestException as e:
            logging.error(f"Error fetching metadata: {e}")
        except ValueError as e:
            logging.error(f"Invalid JSON response: {e}")

        return None

    def inference(self) -> bool:
        """
        Start image generation inference.

        Returns:
            True if successful, False otherwise
        """
        url = f"{self.BASE_URL}/sample"
        headers, cookies = self._get_request_params()

        payload = {
            "aspect_ratio": self.aspect_ratio,
            "channel_id": self.channel_id,
            "prompt": self.prompt,
            "raw_or_fun": "raw",
            "speed": "slow",
            "style": "photo",
            "user_id": self.user_id
        }

        try:
            response = requests.post(
                url,
                headers=headers,
                cookies=cookies,
                json=payload,
                timeout=self.request_timeout
            )
            response.raise_for_status()

            data = response.json()
            request_id = data.get("request_id")

            if not request_id:
                logging.error("No request_id in response")
                return False

            self._log_info("Generation request sent. Waiting for response...")
            return self._poll_for_completion(request_id)

        except requests.Timeout:
            logging.error("Timeout while sending inference request")
        except requests.RequestException as e:
            logging.error(f"Error during inference request: {e}")
        except ValueError as e:
            logging.error(f"Invalid JSON response: {e}")

        return False

    def _poll_for_completion(self, request_id: str) -> bool:
        """
        Poll for generation completion.

        Args:
            request_id: The request ID to poll for

        Returns:
            True if successful, False otherwise
        """
        end_time = datetime.now() + timedelta(minutes=self.max_wait_minutes)

        while datetime.now() < end_time:
            image_data = self.fetch_generation_metadata(request_id)

            if image_data:
                responses = image_data.get("responses", [])

                if not isinstance(responses, list):
                    logging.error("Invalid responses format: expected list")
                    return False

                if not responses:
                    logging.warning("No images in response")
                    return False

                return self.download_images(responses)

            sleep(self.poll_interval)

        # Timeout occurred
        logging.error(
            f"Timeout: Image generation did not complete within "
            f"{self.max_wait_minutes} minutes"
        )
        return False

    def download_images(self, responses: List[Dict[str, Any]]) -> bool:
        """
        Download all images from the response.

        Args:
            responses: List of response dictionaries containing image data

        Returns:
            True if all downloads successful, False otherwise
        """
        # Return False if no responses to download
        if not responses:
            logging.warning("No images to download (empty responses list)")
            return False

        headers, cookies = self._get_request_params()
        downloaded_files = []
        all_success = True

        for i, response in enumerate(responses):
            if not isinstance(response, dict):
                logging.error(f"Invalid response format at index {i}")
                all_success = False
                continue

            response_id = response.get('response_id')
            if not response_id:
                logging.error(f"Missing response_id at index {i}")
                all_success = False
                continue

            image_url = f"{self.BASE_URL}/direct/{response_id}"
            file_path = self._download_single_image(image_url, headers, cookies, i)

            if file_path:
                downloaded_files.append(file_path)
            else:
                all_success = False

        if downloaded_files:
            self._log_info(
                f"Successfully downloaded {len(downloaded_files)}/{len(responses)} "
                f"images to {self.output_dir}"
            )

        return all_success and len(downloaded_files) == len(responses)

    def _download_single_image(
        self,
        image_url: str,
        headers: Dict[str, str],
        cookies: Dict[str, str],
        index: int
    ) -> Optional[str]:
        """
        Download a single image.

        Args:
            image_url: URL of the image to download
            headers: Request headers
            cookies: Request cookies
            index: Image index for filename

        Returns:
            File path if successful, None otherwise
        """
        try:
            os.makedirs(self.output_dir, exist_ok=True)
        except OSError as e:
            logging.error(f"Failed to create output directory: {e}")
            return None

        # Create unique filename with timestamp to prevent overwrites
        sanitized_prompt = re.sub(r'[^\w\s\'-]', '', self.prompt).replace(' ', '_')
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{sanitized_prompt}_{timestamp}_{index}.jpeg"
        file_path = os.path.join(self.output_dir, filename)

        try:
            response = requests.get(
                image_url,
                headers=headers,
                cookies=cookies,
                stream=True,
                timeout=self.request_timeout
            )
            response.raise_for_status()

            with open(file_path, "wb") as f:
                shutil.copyfileobj(response.raw, f)

            self._log_info(f"Downloaded image to {file_path}")
            return file_path

        except requests.Timeout:
            logging.error(f"Timeout while downloading image {index}")
        except requests.RequestException as e:
            logging.error(f"Error downloading image {index}: {e}")
        except IOError as e:
            logging.error(f"Error writing image file {file_path}: {e}")

        return None

    def _get_request_params(self) -> Tuple[Dict[str, str], Dict[str, str]]:
        """
        Get headers and cookies for requests.

        Returns:
            Tuple of (headers dict, cookies dict)
        """
        headers = {
            "Accept": "*/*",
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        cookies = {
            "session_cookie": self.session_cookie_token
        }
        return headers, cookies


# Example usage
if __name__ == "__main__":
    # Example configuration
    SESSION_TOKEN = os.getenv("IDEOGRAM_SESSION_TOKEN", "")

    if not SESSION_TOKEN:
        print("Error: Please set IDEOGRAM_SESSION_TOKEN environment variable")
        exit(1)

    try:
        wrapper = IdeogramWrapper(
            session_cookie_token=SESSION_TOKEN,
            prompt="A beautiful sunset over mountains",
            aspect_ratio="landscape",
            output_dir="generated_images",
            enable_logging=True
        )

        success = wrapper.inference()

        if success:
            print("Image generation completed successfully!")
        else:
            print("Image generation failed. Check logs for details.")
            exit(1)

    except ValueError as e:
        print(f"Configuration error: {e}")
        exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        exit(1)
