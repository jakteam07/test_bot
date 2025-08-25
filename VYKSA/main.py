from aiogram import types, Dispatcher, Bot
from aiogram.utils import executor
from credits import *
from helpers import *
from data import *
import aiogram.dispatcher.filters as filters
from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup
from aiogram.contrib.fsm_storage.memory import MemoryStorage


bot = Bot(token=token, parse_mode="HTML")
dp = Dispatcher(bot, storage=MemoryStorage())

@dp.message_handler(commands="start", state="*")
async def start(message: types.Message, state: FSMContext):
    await message.reply('Добро пожаловать в бот Признания Выкса! Вы можете прислать сюда свою новость для того, чтобы предложить ее к публикации! Не чаще чем раз в час!')


@dp.message_handler(content_types=['photo'])
async def handle_photo_caption(message: types.Message, state: FSMContext):
    id = all_id()
    if not message.chat.id in id:
        time_user = check_time()
        add_data(message.chat.id, message.chat.first_name, message.chat.last_name, time_user)
        if message.caption:
            try:
                await bot.forward_message(
                    chat_id=moderation_chat_id,
                    from_chat_id=message.chat.id,
                    message_id=message.message_id)

            except Exception as e:
                await message.answer(f"Ошибка при пересылке: {e}")
        else:
            await message.answer('Ошибка! <b>Добавьте подпись под фото.</b>')
    else:
        time_user = check_time()
        time_db = all_time(message.chat.id)
        time_user_datetime = datetime.strptime("1900-01-01 " + time_user, "%Y-%m-%d %H:%M:%S")
        time_db_datetime = datetime.strptime("1900-01-01 " + time_db, "%Y-%m-%d %H:%M:%S")
        minus = time_user_datetime - time_db_datetime
        if minus.total_seconds() >= 3600:
            upd_time(time_user, message.chat.id)
            if message.caption:
                try:
                    await bot.forward_message(
                        chat_id=moderation_chat_id,
                        from_chat_id=message.chat.id,
                        message_id=message.message_id)

                except Exception as e:
                    await message.answer(f"Ошибка при пересылке: {e}")
            else:
                await message.answer('Ошибка! <b>Добавьте подпись под фото.</b>')
        else:
            await message.answer('<b>Вы не можете отправить сообщение, так как 1 час ещё не прошёл!</b>')



@dp.message_handler(content_types=['video'])
async def handle_photo_caption(message: types.Message, state: FSMContext):
    id = all_id()
    if not message.chat.id in id:
        time_user = check_time()
        add_data(message.chat.id, message.chat.first_name, message.chat.last_name, time_user)
        if message.caption:
            try:
                await bot.forward_message(
                    chat_id=moderation_chat_id,
                    from_chat_id=message.chat.id,
                    message_id=message.message_id)

            except Exception as e:
                await message.answer(f"Ошибка при пересылке: {e}")
        else:
            await message.answer('Ошибка! <b>Добавьте подпись под видео.</b>')
    else:
        time_user = check_time()
        time_db = all_time(message.chat.id)
        time_user_datetime = datetime.strptime("1900-01-01 " + time_user, "%Y-%m-%d %H:%M:%S")
        time_db_datetime = datetime.strptime("1900-01-01 " + time_db, "%Y-%m-%d %H:%M:%S")
        minus = time_user_datetime - time_db_datetime
        if minus.total_seconds() >= 3600:
            upd_time(time_user, message.chat.id)
            if message.caption:
                try:
                    await bot.forward_message(
                        chat_id=moderation_chat_id,
                        from_chat_id=message.chat.id,
                        message_id=message.message_id)

                except Exception as e:
                    await message.answer(f"Ошибка при пересылке: {e}")
            else:
                await message.answer('Ошибка! <b>Добавьте подпись под видео.</b>')
        else:
            await message.answer('<b>Вы не можете отправить сообщение, так как 1 час ещё не прошёл!</b>')


@dp.message_handler(content_types=['animation'])
async def handle_photo_caption(message: types.Message, state: FSMContext):
    id = all_id()
    if not message.chat.id in id:
        time_user = check_time()
        add_data(message.chat.id, message.chat.first_name, message.chat.last_name, time_user)
        if message.caption:
            try:
                await bot.forward_message(
                    chat_id=moderation_chat_id,
                    from_chat_id=message.chat.id,
                    message_id=message.message_id)

            except Exception as e:
                await message.answer(f"Ошибка при пересылке: {e}")
        else:
            await message.answer('Ошибка! <b>Добавьте подпись под GIF-анимацией.</b>')
    else:
        time_user = check_time()
        time_db = all_time(message.chat.id)
        time_user_datetime = datetime.strptime("1900-01-01 " + time_user, "%Y-%m-%d %H:%M:%S")
        time_db_datetime = datetime.strptime("1900-01-01 " + time_db, "%Y-%m-%d %H:%M:%S")
        minus = time_user_datetime - time_db_datetime
        if minus.total_seconds() >= 3600:
            upd_time(time_user, message.chat.id)
            if message.caption:
                try:
                    await bot.forward_message(
                        chat_id=moderation_chat_id,
                        from_chat_id=message.chat.id,
                        message_id=message.message_id)

                except Exception as e:
                    await message.answer(f"Ошибка при пересылке: {e}")
            else:
                await message.answer('Ошибка! <b>Добавьте подпись под GIF-анимацией.</b>')
        else:
            await message.answer('<b>Вы не можете отправить сообщение, так как 1 час ещё не прошёл!</b>')


@dp.message_handler(content_types=['text'])
async def handle_photo_caption(message: types.Message, state: FSMContext):
    id = all_id()
    if not message.chat.id in id:
        time_user = check_time()
        add_data(message.chat.id, message.chat.first_name, message.chat.last_name, time_user)
        try:
            await bot.forward_message(
                chat_id=moderation_chat_id,
                from_chat_id=message.chat.id,
                message_id=message.message_id)

        except Exception as e:
            await message.answer(f"Ошибка при пересылке: {e}")
    else:
        time_user = check_time()
        time_db = all_time(message.chat.id)
        time_user_datetime = datetime.strptime("1900-01-01 " + time_user, "%Y-%m-%d %H:%M:%S")
        time_db_datetime = datetime.strptime("1900-01-01 " + time_db, "%Y-%m-%d %H:%M:%S")
        minus = time_user_datetime - time_db_datetime
        if minus.total_seconds() >= 3600:
            upd_time(time_user, message.chat.id)
            try:
                await bot.forward_message(
                    chat_id=moderation_chat_id,
                    from_chat_id=message.chat.id,
                    message_id=message.message_id)

            except Exception as e:
                await message.answer(f"Ошибка при пересылке: {e}")
        else:
            await message.answer('<b>Вы не можете отправить сообщение, так как 1 час ещё не прошёл!</b>')
    

executor.start_polling(dp, skip_updates=True)