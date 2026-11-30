from base import RondeTest

from ronde_de_cadeaux.cli import _main as main  # On ne set pas `email_validator.CHECK_DELIVERABILITY = True`
from ronde_de_cadeaux.parser import ParserArgs
from ronde_de_cadeaux.tools import ErrorCode


class ParserTest(RondeTest):
    def test_email_test_no_auth(self):
        self.assertEqual(main("--test-email"), ErrorCode.ERROR_ARGPARSE)

    def test_at_least_one_action(self):
        self.assertEqual(main(argv=["--people", self.example_people_yaml]), ErrorCode.ERROR_ARGPARSE)

    def test_auth_no_message(self):
        self.assertEqual(main(argv=["--email", self.example_email_config]), ErrorCode.ERROR_ARGPARSE)

    def test_no_input_file(self):
        self.assertEqual(main(argv="--show"), ErrorCode.ERROR_ARGPARSE)

    def test_already_existing_file(self):
        self.assertEqual(
            main(argv=["--people", self.example_people_yaml, "--output", self.get_existing_file(".txt")]), ErrorCode.ERROR_ARGPARSE
        )

    def test_non_existing_files(self):
        self.assertEqual(main(argv=["--test-email", "--email", self.get_non_existing_file(".yaml")]), ErrorCode.ERROR_ARGPARSE)

        self.assertEqual(main(argv=["--people", self.get_non_existing_file(".yaml"), "--show"]), ErrorCode.ERROR_ARGPARSE)

    def test_test_email_with_people(self):
        self.assertEqual(
            main(
                argv=[
                    "--test-email",
                    "--email",
                    self.example_email_config,
                    "--people",
                    self.example_people_csv,
                ]
            ),
            ErrorCode.ERROR_ARGPARSE,
        )

    def test_correct_arguments_yaml(self):
        output = self.get_existing_file(".txt")
        args = ParserArgs(
            custom_args=[
                "--people",
                self.example_people_yaml,
                "--output",
                output,
                "--overwrite",
                "--email",
                self.example_email_config,
                "--template",
                self.example_message_html,
                "--show",
                "--seed",
                "42",
            ]
        )
        self.assertEqual(args.seed, "42")
        self.assertTrue(args.show)
        self.assertEqual(str(args.output), output)
        self.assertIsNotNone(args.email)
        assert args.email is not None
        self.assertTrue(args.email.config.copy_to_sent_folder)

    def test_correct_arguments_csv(self):
        output = self.get_non_existing_file(".txt")
        args = ParserArgs(
            custom_args=[
                "--people",
                self.example_people_csv,
                "--output",
                output,
                "--template",
                self.example_message_html,
                "--show",
            ]
        )
        self.assertTrue(args.show)
        self.assertEqual(str(args.output), output)
        self.assertIsNone(args.email)
