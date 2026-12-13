from typing import Callable

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse as Response


class Account:
    def __init__(self, login: str):
        self.storage: IAccountDataSource | None = None
        self.login = login
        self.active_session: int | None = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> int | None:
        return self.active_session

    def withdraw(self, amount: float) -> Response:
        return self._run(
            lambda storage, session: storage.withdraw(self.login, session, amount),
            balance_codes=(Response.SUCCEED, Response.NO_MONEY),
            accepts_incorrect_session=True,
        )

    def deposit(self, amount: float) -> Response:
        return self._run(
            lambda storage, session: storage.deposit(self.login, session, amount)
        )

    def get_balance(self) -> Response:
        return self._run(
            lambda storage, session: storage.get_balance(self.login, session),
            accepts_incorrect_session=True,
        )

    def _run(
        self,
        operation: Callable[[IAccountDataSource, int], Response],
        balance_codes: tuple[int, ...] = (Response.SUCCEED,),
        accepts_incorrect_session: bool = False,
    ) -> Response:
        storage = self.storage
        session = self.active_session
        if storage is None:
            return Response.CONNECTION_ERROR_RESPONSE
        if session is None:
            return Response.NOT_LOGGED_RESPONSE

        response = operation(storage, session)
        return self._normalize_response(
            response, balance_codes, accepts_incorrect_session
        )

    @staticmethod
    def _normalize_response(
        response: Response,
        balance_codes: tuple[int, ...],
        accepts_incorrect_session: bool,
    ) -> Response:
        if response.code == Response.CONNECTION_ERROR:
            return Response.CONNECTION_ERROR_RESPONSE
        if response.code == Response.NOT_LOGGED:
            return Response.NOT_LOGGED_RESPONSE
        if response.code == Response.INCORRECT_SESSION and accepts_incorrect_session:
            return Response.INCORRECT_SESSION_RESPONSE
        if response.code == Response.UNDEFINED_ERROR:
            return response
        if response.code in balance_codes and isinstance(response.body, float):
            return Response(response.code, response.body)
        return Response(Response.INCORRECT_RESPONSE, response)

    def init_data_storage(self, accounts_data: IAccountDataSource | None) -> None:
        self.storage = accounts_data
