class CSVReaderError(Exception):
    pass

class EmptyFileError(CSVReaderError):
    pass

class CSVParsingError(CSVReaderError):
    pass