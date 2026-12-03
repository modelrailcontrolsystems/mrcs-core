"""
Created on 3 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

Common base classes for MRCS unit tests.

maxDiff = None - show the full diff on assertEqual failure, rather than a truncated one.

Test data files are located in a 'data' directory alongside the test module that defines the test class.

Scratch files - files written by tests - are located in the MRCS test directory, ~/MRCS/tests by default.

Command line argument classes are tested by patching sys.argv, then constructing the class.

https://docs.python.org/3/library/unittest.html#unittest.TestCase.maxDiff
"""

import inspect
import io
import json
import os
import sys
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from typing import Protocol
from unittest.mock import patch

from mrcs_core.sys.host import Host


# --------------------------------------------------------------------------------------------------------------------

class ArgsConstructable[T](Protocol):
    """
    Any command line argument class whose constructor takes a description and parses sys.argv - e.g. LayoutArgs.
    """

    def __call__(self, description: str, /) -> T: ...


# --------------------------------------------------------------------------------------------------------------------

class DataFileMixin(object):
    """
    Access to test data files in the 'data' directory alongside the module of the concrete test class.
    """

    @classmethod
    def data_path(cls, filename: str) -> Path:
        return Path(inspect.getfile(cls)).parent / 'data' / filename


    @classmethod
    def load_json(cls, filename: str):
        with open(cls.data_path(filename)) as fp:
            return json.load(fp)


    @classmethod
    def load_jsonable[T](cls, type_: type[T], filename: str, **kwargs) -> T:
        """
        type_ must have a construct_from_jdict(jdict, ..) class method - e.g. a JSONable subclass.
        """
        return type_.construct_from_jdict(cls.load_json(filename), **kwargs)


# --------------------------------------------------------------------------------------------------------------------

class ScratchFileMixin(object):
    """
    Access to files written by tests, in the MRCS test directory. The directory is created on demand.
    """

    @classmethod
    def scratch_path(cls, filename: str) -> str:
        test_dir = os.path.join(Host.mrcs_abs_dir(), Host.test_dir())
        os.makedirs(test_dir, exist_ok=True)

        return os.path.join(test_dir, filename)


    @classmethod
    def remove_scratch_file(cls, filename: str):
        try:
            os.remove(cls.scratch_path(filename))
        except FileNotFoundError:
            pass


# --------------------------------------------------------------------------------------------------------------------

class ArgsMixin(object):
    """
    Construct command line argument classes from a given argv, rather than the real sys.argv.
    """

    __PROG = 'test'
    __DESCRIPTION = 'test'


    @classmethod
    def parse_args[T](cls, args_class: ArgsConstructable[T], *argv: str) -> T:
        with patch.object(sys, 'argv', [cls.__PROG, *argv]):
            return args_class(cls.__DESCRIPTION)


    @classmethod
    def assertArgsRejected(cls, args_class: ArgsConstructable, *argv: str) -> str:
        """
        Assert that the argv is rejected - i.e. the parser exits with an error. Returns the parser's error output,
        which is captured rather than written to stderr.
        """
        stderr = io.StringIO()

        try:
            with patch.object(sys, 'argv', [cls.__PROG, *argv]), redirect_stderr(stderr):
                args_class(cls.__DESCRIPTION)

        except SystemExit as ex:
            if ex.code in (None, 0):
                raise AssertionError(f'argv {list(argv)} exited without error')

            return stderr.getvalue()

        raise AssertionError(f'argv {list(argv)} was not rejected')


# --------------------------------------------------------------------------------------------------------------------

class MRCSTestCase(DataFileMixin, ScratchFileMixin, ArgsMixin, unittest.TestCase):
    """
    Base class for synchronous MRCS tests.
    """

    maxDiff = None


# --------------------------------------------------------------------------------------------------------------------

class MRCSAsyncTestCase(DataFileMixin, ScratchFileMixin, ArgsMixin, unittest.IsolatedAsyncioTestCase):
    """
    Base class for asynchronous MRCS tests.
    """

    maxDiff = None
