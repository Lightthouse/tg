# telegram_bot.py
from telegram import Bot
from telegram.error import TelegramError
import asyncio
from typing import Optional, List, Union
import logging

from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


class TelegramSettings(BaseSettings):
    bot_token: str
    test_group_id: str
    kinopolka_group_id: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        env_prefix="TELEGRAM_"
    )


class TelegramBot:
    def __init__(self, token: Optional[str] = None, chat_id: Optional[str] = None):
        telegram_settings = TelegramSettings()

        self.token = token or telegram_settings.bot_token
        self.chat_id = chat_id or telegram_settings.chat_id
        self.bot = Bot(token=self.token)

    async def send_message(
            self,
            text: str,
            parse_mode: Optional[str] = "HTML",
            disable_web_page_preview: bool = False,
            disable_notification: bool = False,
            protect_content: bool = False
    ) -> bool:
        """
        Отправка текстового сообщения в группу

        :param text: Текст сообщения
        :param parse_mode: Форматирование (HTML, Markdown, MarkdownV2)
        :param disable_web_page_preview: Отключить превью ссылок
        :param disable_notification: Отключить уведомления
        :param protect_content: Защита содержимого
        :return: Успешность отправки
        """
        try:
            await self.bot.send_message(
                chat_id=self.chat_id,
                text=text,
                parse_mode=parse_mode,
                disable_web_page_preview=disable_web_page_preview,
                disable_notification=disable_notification,
                protect_content=protect_content
            )
            logger.info(f"Сообщение отправлено в чат {self.chat_id}")
            return True
        except TelegramError as e:
            logger.error(f"Ошибка отправки сообщения: {e}")
            return False

    async def send_photo(
            self,
            photo: Union[str, bytes],
            caption: Optional[str] = None,
            parse_mode: Optional[str] = "HTML"
    ) -> bool:
        """
        Отправка фото в группу

        :param photo: URL или bytes изображения
        :param caption: Подпись к фото
        :param parse_mode: Форматирование подписи
        """
        try:
            await self.bot.send_photo(
                chat_id=self.chat_id,
                photo=photo,
                caption=caption,
                parse_mode=parse_mode
            )
            logger.info(f"Фото отправлено в чат {self.chat_id}")
            return True
        except TelegramError as e:
            logger.error(f"Ошибка отправки фото: {e}")
            return False

    async def send_document(
            self,
            document: Union[str, bytes],
            caption: Optional[str] = None,
            filename: Optional[str] = None
    ) -> bool:
        """
        Отправка документа в группу
        """
        try:
            await self.bot.send_document(
                chat_id=self.chat_id,
                document=document,
                caption=caption,
                filename=filename
            )
            logger.info(f"Документ отправлен в чат {self.chat_id}")
            return True
        except TelegramError as e:
            logger.error(f"Ошибка отправки документа: {e}")
            return False

    async def send_batch_messages(
            self,
            messages: List[str],
            delay: float = 1.0
    ) -> List[bool]:
        """
        Отправка нескольких сообщений с задержкой
        """
        results = []
        for message in messages:
            success = await self.send_message(message)
            results.append(success)
            await asyncio.sleep(delay)  # Задержка между сообщениями
        return results

    def send_message_sync(
            self,
            text: str,
            **kwargs
    ) -> bool:
        """
        Синхронная версия отправки сообщения
        """
        return asyncio.run(self.send_message(text, **kwargs))


# Синхронная функция для удобства
def send_telegram_message(
        text: str,
        token: Optional[str] = None,
        chat_id: Optional[str] = None,
        **kwargs
) -> bool:
    """
    Упрощенная синхронная функция отправки сообщения
    """
    bot = TelegramBot(token=token, chat_id=chat_id)
    return bot.send_message_sync(text, **kwargs)