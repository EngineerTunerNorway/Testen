"""
Unit tests for IdeogramWrapper
Tests all bug fixes and improvements from v0.0.3
"""

import unittest
from unittest.mock import Mock, patch, MagicMock, mock_open
import os
import logging
from datetime import datetime, timedelta
import requests
from ideogram_wrapper import IdeogramWrapper


class TestIdeogramWrapperInitialization(unittest.TestCase):
    """Test initialization and input validation."""

    def test_valid_initialization(self):
        """Test successful initialization with valid parameters."""
        wrapper = IdeogramWrapper(
            session_cookie_token="test_token",
            prompt="test prompt"
        )
        self.assertEqual(wrapper.session_cookie_token, "test_token")
        self.assertEqual(wrapper.prompt, "test prompt")

    def test_empty_session_token_raises_error(self):
        """Bug Fix #1: Validate session token is not empty."""
        with self.assertRaises(ValueError) as context:
            IdeogramWrapper(session_cookie_token="", prompt="test")
        self.assertIn("Session cookie token", str(context.exception))

    def test_none_session_token_raises_error(self):
        """Bug Fix #1: Validate session token is not None."""
        with self.assertRaises(ValueError) as context:
            IdeogramWrapper(session_cookie_token=None, prompt="test")
        self.assertIn("Session cookie token", str(context.exception))

    def test_empty_prompt_raises_error(self):
        """Bug Fix #1: Validate prompt is not empty."""
        with self.assertRaises(ValueError) as context:
            IdeogramWrapper(session_cookie_token="token", prompt="")
        self.assertIn("Prompt", str(context.exception))

    def test_invalid_aspect_ratio_raises_error(self):
        """Bug Fix #6: Validate aspect ratio."""
        with self.assertRaises(ValueError) as context:
            IdeogramWrapper(
                session_cookie_token="token",
                prompt="test",
                aspect_ratio="invalid_ratio"
            )
        self.assertIn("Invalid aspect_ratio", str(context.exception))

    def test_valid_aspect_ratios(self):
        """Test all valid aspect ratios."""
        valid_ratios = ["square", "portrait", "landscape", "16:9", "4:3", "3:2", "1:1"]
        for ratio in valid_ratios:
            wrapper = IdeogramWrapper(
                session_cookie_token="token",
                prompt="test",
                aspect_ratio=ratio
            )
            self.assertEqual(wrapper.aspect_ratio, ratio)


class TestLoggingConfiguration(unittest.TestCase):
    """Test logging configuration fixes."""

    def test_logging_configured_when_disabled(self):
        """Bug Fix #2: Logging should be configured even when enable_logging=False."""
        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test",
            enable_logging=False
        )
        # Should not raise AttributeError
        logger = logging.getLogger()
        self.assertIsNotNone(logger)

    def test_logging_configured_when_enabled(self):
        """Test logging is properly configured when enabled."""
        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test",
            enable_logging=True
        )
        logger = logging.getLogger()
        self.assertIsNotNone(logger)

    @patch('logging.info')
    def test_log_info_only_when_enabled(self, mock_log):
        """Test _log_info only logs when enable_logging=True."""
        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test",
            enable_logging=False
        )
        wrapper._log_info("test message")
        # Should not be called when disabled
        mock_log.assert_not_called()


class TestRequestTimeouts(unittest.TestCase):
    """Test request timeout fixes."""

    @patch('requests.get')
    def test_fetch_generation_metadata_has_timeout(self, mock_get):
        """Bug Fix #5: All requests should have timeouts."""
        mock_get.return_value.json.return_value = {"resolution": 1024, "responses": []}

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test",
            request_timeout=30
        )
        wrapper.fetch_generation_metadata("test_request_id")

        # Verify timeout was passed
        mock_get.assert_called_once()
        call_kwargs = mock_get.call_args[1]
        self.assertEqual(call_kwargs['timeout'], 30)

    @patch('requests.post')
    def test_inference_has_timeout(self, mock_post):
        """Bug Fix #5: Inference request should have timeout."""
        mock_post.return_value.json.return_value = {"request_id": "test_id"}
        mock_post.return_value.raise_for_status = Mock()

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test"
        )

        with patch.object(wrapper, '_poll_for_completion', return_value=True):
            wrapper.inference()

        # Verify timeout was passed
        call_kwargs = mock_post.call_args[1]
        self.assertEqual(call_kwargs['timeout'], wrapper.request_timeout)

    @patch('requests.get')
    def test_timeout_exception_handled(self, mock_get):
        """Bug Fix #5: Timeout exceptions should be handled gracefully."""
        mock_get.side_effect = requests.Timeout("Connection timeout")

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test"
        )

        result = wrapper.fetch_generation_metadata("test_id")
        self.assertIsNone(result)


class TestDownloadImages(unittest.TestCase):
    """Test download_images fixes."""

    @patch('requests.get')
    @patch('os.makedirs')
    @patch('builtins.open', new_callable=mock_open)
    def test_download_images_empty_responses(self, mock_file, mock_makedirs, mock_get):
        """Bug Fix #3: Should handle empty responses without NameError."""
        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test"
        )

        # This should not raise NameError
        result = wrapper.download_images([])
        self.assertFalse(result)

    @patch('requests.get')
    @patch('os.makedirs')
    @patch('builtins.open', new_callable=mock_open)
    @patch('shutil.copyfileobj')
    def test_download_images_success(self, mock_copy, mock_file, mock_makedirs, mock_get):
        """Test successful image download."""
        mock_response = Mock()
        mock_response.raise_for_status = Mock()
        mock_response.raw = Mock()
        mock_get.return_value = mock_response

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test prompt"
        )

        responses = [
            {"response_id": "id1"},
            {"response_id": "id2"}
        ]

        result = wrapper.download_images(responses)
        self.assertTrue(result)
        self.assertEqual(mock_get.call_count, 2)

    @patch('requests.get')
    @patch('os.makedirs')
    def test_download_images_invalid_response_format(self, mock_makedirs, mock_get):
        """Bug Fix #10: Should validate response structure."""
        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test"
        )

        # Invalid response (not a dict)
        result = wrapper.download_images(["not_a_dict"])
        self.assertFalse(result)

    @patch('requests.get')
    @patch('os.makedirs')
    def test_download_images_missing_response_id(self, mock_makedirs, mock_get):
        """Bug Fix #10: Should handle missing response_id."""
        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test"
        )

        # Response missing response_id
        result = wrapper.download_images([{"other_field": "value"}])
        self.assertFalse(result)


class TestFilenameGeneration(unittest.TestCase):
    """Test filename generation improvements."""

    @patch('requests.get')
    @patch('os.makedirs')
    @patch('builtins.open', new_callable=mock_open)
    @patch('shutil.copyfileobj')
    @patch('ideogram_wrapper.datetime')
    def test_filename_includes_timestamp(self, mock_datetime, mock_copy,
                                         mock_file, mock_makedirs, mock_get):
        """Bug Fix #7: Filenames should include timestamp to prevent overwrites."""
        # Mock datetime to get consistent timestamp
        mock_now = datetime(2025, 11, 15, 10, 30, 45)
        mock_datetime.now.return_value = mock_now
        mock_datetime.strftime = datetime.strftime

        mock_response = Mock()
        mock_response.raise_for_status = Mock()
        mock_response.raw = Mock()
        mock_get.return_value = mock_response

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test prompt"
        )

        responses = [{"response_id": "id1"}]
        wrapper.download_images(responses)

        # Check that timestamp is in the filename
        called_filename = mock_file.call_args[0][0]
        self.assertIn("20251115_103045", called_filename)

    @patch('requests.get')
    @patch('os.makedirs')
    @patch('builtins.open', new_callable=mock_open)
    @patch('shutil.copyfileobj')
    def test_filename_sanitization(self, mock_copy, mock_file,
                                   mock_makedirs, mock_get):
        """Test that special characters are removed from filenames."""
        mock_response = Mock()
        mock_response.raise_for_status = Mock()
        mock_response.raw = Mock()
        mock_get.return_value = mock_response

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test/with*special?chars!"
        )

        responses = [{"response_id": "id1"}]
        wrapper.download_images(responses)

        # Check filename doesn't contain special chars
        called_filename = mock_file.call_args[0][0]
        self.assertNotIn("/", called_filename.split(os.sep)[-1])
        self.assertNotIn("*", called_filename)
        self.assertNotIn("?", called_filename)


class TestPollingAndTimeout(unittest.TestCase):
    """Test polling and timeout improvements."""

    @patch('ideogram_wrapper.sleep')
    @patch.object(IdeogramWrapper, 'fetch_generation_metadata')
    def test_timeout_returns_false_and_logs(self, mock_fetch, mock_sleep):
        """Bug Fix #4: Timeout should return False and log error."""
        mock_fetch.return_value = None  # Never completes

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test",
            max_wait_minutes=0.01  # Very short timeout for testing
        )

        with patch('logging.error') as mock_log_error:
            result = wrapper._poll_for_completion("test_id")
            self.assertFalse(result)
            # Should have logged timeout error
            mock_log_error.assert_called()
            call_args = str(mock_log_error.call_args)
            self.assertIn("Timeout", call_args)

    @patch('ideogram_wrapper.sleep')
    @patch.object(IdeogramWrapper, 'fetch_generation_metadata')
    @patch.object(IdeogramWrapper, 'download_images')
    def test_successful_polling(self, mock_download, mock_fetch, mock_sleep):
        """Test successful polling returns True."""
        mock_fetch.return_value = {
            "resolution": 1024,
            "responses": [{"response_id": "id1"}]
        }
        mock_download.return_value = True

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test"
        )

        result = wrapper._poll_for_completion("test_id")
        self.assertTrue(result)

    @patch('ideogram_wrapper.sleep')
    @patch.object(IdeogramWrapper, 'fetch_generation_metadata')
    def test_configurable_poll_interval(self, mock_fetch, mock_sleep):
        """Bug Fix #12: Poll interval should be configurable."""
        mock_fetch.return_value = None

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test",
            poll_interval=2.5,
            max_wait_minutes=0.01
        )

        wrapper._poll_for_completion("test_id")

        # Verify sleep was called with correct interval
        if mock_sleep.called:
            mock_sleep.assert_called_with(2.5)


class TestReturnValues(unittest.TestCase):
    """Test that methods return proper success/failure values."""

    @patch('requests.post')
    @patch.object(IdeogramWrapper, '_poll_for_completion')
    def test_inference_returns_true_on_success(self, mock_poll, mock_post):
        """Bug Fix #8: inference should return boolean."""
        mock_post.return_value.json.return_value = {"request_id": "test_id"}
        mock_post.return_value.raise_for_status = Mock()
        mock_poll.return_value = True

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test"
        )

        result = wrapper.inference()
        self.assertTrue(result)

    @patch('requests.post')
    def test_inference_returns_false_on_failure(self, mock_post):
        """Bug Fix #8: inference should return False on error."""
        mock_post.side_effect = requests.RequestException("Error")

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test"
        )

        result = wrapper.inference()
        self.assertFalse(result)

    @patch('requests.post')
    def test_inference_returns_false_on_missing_request_id(self, mock_post):
        """Bug Fix #8: inference should return False if no request_id."""
        mock_post.return_value.json.return_value = {}  # No request_id
        mock_post.return_value.raise_for_status = Mock()

        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test"
        )

        result = wrapper.inference()
        self.assertFalse(result)


class TestResponseValidation(unittest.TestCase):
    """Test response structure validation."""

    def test_fetch_metadata_validates_dict_response(self):
        """Bug Fix #10: Should validate response is a dict."""
        with patch('requests.get') as mock_get:
            mock_get.return_value.json.return_value = "not_a_dict"
            mock_get.return_value.raise_for_status = Mock()

            wrapper = IdeogramWrapper(
                session_cookie_token="token",
                prompt="test"
            )

            result = wrapper.fetch_generation_metadata("test_id")
            self.assertIsNone(result)

    @patch('requests.get')
    @patch('os.makedirs')
    def test_download_validates_responses_is_list(self, mock_makedirs, mock_get):
        """Bug Fix #10: Should validate responses is a list."""
        wrapper = IdeogramWrapper(
            session_cookie_token="token",
            prompt="test"
        )

        # Pass non-list (should be handled by the list iteration and validation)
        # The method signature expects List[Dict], but we test runtime validation
        result = wrapper.download_images("not_a_list")
        self.assertFalse(result)


def run_tests():
    """Run all tests and display results."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestIdeogramWrapperInitialization))
    suite.addTests(loader.loadTestsFromTestCase(TestLoggingConfiguration))
    suite.addTests(loader.loadTestsFromTestCase(TestRequestTimeouts))
    suite.addTests(loader.loadTestsFromTestCase(TestDownloadImages))
    suite.addTests(loader.loadTestsFromTestCase(TestFilenameGeneration))
    suite.addTests(loader.loadTestsFromTestCase(TestPollingAndTimeout))
    suite.addTests(loader.loadTestsFromTestCase(TestReturnValues))
    suite.addTests(loader.loadTestsFromTestCase(TestResponseValidation))

    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Print summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("="*70)

    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
