const { StatusCodes, ReasonPhrases } = require('http-status-codes');

class ErrorResponse {
  error;
  message;
  constructor(error, message) {
    this.error = error;
    this.message = message;
  }
}

const sendBadRequest = (res, message) => {
  if (message == null) {
    res.status(StatusCodes.BAD_REQUEST)
      .json(new ErrorResponse(ReasonPhrases.BAD_REQUEST));
  } else {
    res.status(StatusCodes.BAD_REQUEST)
      .json(new ErrorResponse(ReasonPhrases.BAD_REQUEST, message));
  }
}

const sendNotFound = (res, message) => {
  if (message == null) {
    res.status(StatusCodes.NOT_FOUND)
      .json(new ErrorResponse(ReasonPhrases.NOT_FOUND));
  } else {
    res.status(StatusCodes.NOT_FOUND)
      .json(new ErrorResponse(ReasonPhrases.NOT_FOUND, message));
  }
}

const sendInternalServerError = (res, message) => {
  if (message == null) {
    res.status(StatusCodes.INTERNAL_SERVER_ERROR)
      .json(new ErrorResponse(ReasonPhrases.INTERNAL_SERVER_ERROR));
  } else {
    res.status(StatusCodes.INTERNAL_SERVER_ERROR)
      .json(new ErrorResponse(ReasonPhrases.INTERNAL_SERVER_ERROR, message));
  }
}

module.exports = {
    ErrorResponse,
    sendBadRequest,
    sendNotFound,
    sendInternalServerError
};