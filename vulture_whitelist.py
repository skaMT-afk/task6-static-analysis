"""Public members that Vulture cannot see callers for when scanning src alone."""

from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client

Client.get_account_manager  # Public accessor for external tests.
IAuthorizationSource.ping  # Part of the source interface.
ApiClient.ping  # Implementation of the interface.

# Public response singletons provided by the original response API.
OperationResponse.ACCOUNT_MANAGER_RESPONSE
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE
OperationResponse.UNDEFINED_ERROR_RESPONSE
OperationResponse.SUCCEED_RESPONSE
OperationResponse.NO_MONEY_RESPONSE
OperationResponse.ENCODING_ERROR_RESPONSE
OperationResponse.ALREADY_INITIATED_RESPONSE
OperationResponse.NULL_ARGUMENT_EXCEPTION
