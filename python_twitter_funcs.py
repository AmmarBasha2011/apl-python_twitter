"""مولّد تلقائياً — مكتبة python_twitter لـ APL.

مكتبة twitter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية twitter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_TWITTER_FUNCS = {
    "تويتير_ابي_ابي": "twitter.api.Api",
    "تويتير_ابي_ابي_إنشاء_بلوك": "twitter.api.Api.CreateBlock",
    "تويتير_ابي_ابي_إنشاء_سوبسكريبتيون": "twitter.api.Api.CreateSubscription",
    "تويتير_ابي_ابي_إنشاء_فافوريت": "twitter.api.Api.CreateFavorite",
    "تويتير_ابي_ابي_إنشاء_فريندشيب": "twitter.api.Api.CreateFriendship",
    "تويتير_ابي_ابي_إنشاء_قائمة": "twitter.api.Api.CreateList",
    "تويتير_ابي_ابي_إنشاء_ليستس_ميمبير": "twitter.api.Api.CreateListsMember",
    "تويتير_ابي_ابي_إنشاء_موت": "twitter.api.Api.CreateMute",
    "تويتير_ابي_ابي_امسح_كريدينتيالس": "twitter.api.Api.ClearCredentials",
    "تويتير_ابي_ابي_اوتجوينج_فريندشيب": "twitter.api.Api.OutgoingFriendship",
    "تويتير_ابي_ابي_بوست_حدّث": "twitter.api.Api.PostUpdate",
    "تويتير_ابي_ابي_بوست_ديريكت_ميساج": "twitter.api.Api.PostDirectMessage",
    "تويتير_ابي_ابي_بوست_ريتويت": "twitter.api.Api.PostRetweet",
    "تويتير_ابي_ابي_بوست_ميديا_ميتاداتا": "twitter.api.Api.PostMediaMetadata",
    "تويتير_ابي_ابي_بوست_وبداتيس": "twitter.api.Api.PostUpdates",
    "تويتير_ابي_ابي_تشيك_معدل_حد": "twitter.api.Api.CheckRateLimit",
    "تويتير_ابي_ابي_جلب_اب_فقط_اوث_توكين": "twitter.api.Api.GetAppOnlyAuthToken",
    "تويتير_ابي_ابي_جلب_بلوكس": "twitter.api.Api.GetBlocks",
    "تويتير_ابي_ابي_جلب_بلوكس_I_دس": "twitter.api.Api.GetBlocksIDs",
    "تويتير_ابي_ابي_جلب_بلوكس_I_دس_باجيد": "twitter.api.Api.GetBlocksIDsPaged",
    "تويتير_ابي_ابي_جلب_بلوكس_باجيد": "twitter.api.Api.GetBlocksPaged",
    "تويتير_ابي_ابي_جلب_تدفق_صفّي": "twitter.api.Api.GetStreamFilter",
    "تويتير_ابي_ابي_جلب_تدفق_عينة": "twitter.api.Api.GetStreamSample",
    "تويتير_ابي_ابي_جلب_تريندس_كورينت": "twitter.api.Api.GetTrendsCurrent",
    "تويتير_ابي_ابي_جلب_تريندس_ويد": "twitter.api.Api.GetTrendsWoeid",
    "تويتير_ابي_ابي_جلب_ديريكت_ميساجيس": "twitter.api.Api.GetDirectMessages",
    "تويتير_ابي_ابي_جلب_ريبليس": "twitter.api.Api.GetReplies",
    "تويتير_ابي_ابي_جلب_ريتويتس": "twitter.api.Api.GetRetweets",
    "تويتير_ابي_ابي_جلب_ريتويتس_من_مي": "twitter.api.Api.GetRetweetsOfMe",
    "تويتير_ابي_ابي_جلب_ريتويتيرس": "twitter.api.Api.GetRetweeters",
    "تويتير_ابي_ابي_جلب_ستاتوس": "twitter.api.Api.GetStatus",
    "تويتير_ابي_ابي_جلب_ستاتوس_ويمبيد": "twitter.api.Api.GetStatusOembed",
    "تويتير_ابي_ابي_جلب_ستاتوسيس": "twitter.api.Api.GetStatuses",
    "تويتير_ابي_ابي_جلب_سوبسكريبتيونس": "twitter.api.Api.GetSubscriptions",
    "تويتير_ابي_ابي_جلب_سيرتش": "twitter.api.Api.GetSearch",
    "تويتير_ابي_ابي_جلب_سينت_ديريكت_ميساجيس": "twitter.api.Api.GetSentDirectMessages",
    "تويتير_ابي_ابي_جلب_شورت_ورل_طول": "twitter.api.Api.GetShortUrlLength",
    "تويتير_ابي_ابي_جلب_فافوريتيس": "twitter.api.Api.GetFavorites",
    "تويتير_ابي_ابي_جلب_فريند_I_دس": "twitter.api.Api.GetFriendIDs",
    "تويتير_ابي_ابي_جلب_فريند_I_دس_باجيد": "twitter.api.Api.GetFriendIDsPaged",
    "تويتير_ابي_ابي_جلب_فريندس": "twitter.api.Api.GetFriends",
    "تويتير_ابي_ابي_جلب_فريندس_باجيد": "twitter.api.Api.GetFriendsPaged",
    "تويتير_ابي_ابي_جلب_فولوير_I_دس": "twitter.api.Api.GetFollowerIDs",
    "تويتير_ابي_ابي_جلب_فولوير_I_دس_باجيد": "twitter.api.Api.GetFollowerIDsPaged",
    "تويتير_ابي_ابي_جلب_فولويرس": "twitter.api.Api.GetFollowers",
    "تويتير_ابي_ابي_جلب_فولويرس_باجيد": "twitter.api.Api.GetFollowersPaged",
    "تويتير_ابي_ابي_جلب_قائمة_تيميلين": "twitter.api.Api.GetListTimeline",
    "تويتير_ابي_ابي_جلب_قائمة_ميمبيرس": "twitter.api.Api.GetListMembers",
    "تويتير_ابي_ابي_جلب_قائمة_ميمبيرس_باجيد": "twitter.api.Api.GetListMembersPaged",
    "تويتير_ابي_ابي_جلب_ليستس": "twitter.api.Api.GetLists",
    "تويتير_ابي_ابي_جلب_ليستس_باجيد": "twitter.api.Api.GetListsPaged",
    "تويتير_ابي_ابي_جلب_ليستس_قائمة": "twitter.api.Api.GetListsList",
    "تويتير_ابي_ابي_جلب_موتيس": "twitter.api.Api.GetMutes",
    "تويتير_ابي_ابي_جلب_موتيس_I_دس": "twitter.api.Api.GetMutesIDs",
    "تويتير_ابي_ابي_جلب_موتيس_I_دس_باجيد": "twitter.api.Api.GetMutesIDsPaged",
    "تويتير_ابي_ابي_جلب_موتيس_باجيد": "twitter.api.Api.GetMutesPaged",
    "تويتير_ابي_ابي_جلب_ميمبيرشيبس": "twitter.api.Api.GetMemberships",
    "تويتير_ابي_ابي_جلب_مينتيونس": "twitter.api.Api.GetMentions",
    "تويتير_ابي_ابي_جلب_هوم_تيميلين": "twitter.api.Api.GetHomeTimeline",
    "تويتير_ابي_ابي_جلب_هيلب_كونفيجوراتيون": "twitter.api.Api.GetHelpConfiguration",
    "تويتير_ابي_ابي_جلب_وسير": "twitter.api.Api.GetUser",
    "تويتير_ابي_ابي_جلب_وسير_تدفق": "twitter.api.Api.GetUserStream",
    "تويتير_ابي_ابي_جلب_وسير_تيميلين": "twitter.api.Api.GetUserTimeline",
    "تويتير_ابي_ابي_جلب_وسير_ريتويتس": "twitter.api.Api.GetUserRetweets",
    "تويتير_ابي_ابي_جلب_وسير_سوجيستيون": "twitter.api.Api.GetUserSuggestion",
    "تويتير_ابي_ابي_جلب_وسير_سوجيستيون_كاتيجوريس": "twitter.api.Api.GetUserSuggestionCategories",
    "تويتير_ابي_ابي_جلب_وسيرس_سيرتش": "twitter.api.Api.GetUsersSearch",
    "تويتير_ابي_ابي_حدّث_بانير": "twitter.api.Api.UpdateBanner",
    "تويتير_ابي_ابي_حدّث_بروفيل": "twitter.api.Api.UpdateProfile",
    "تويتير_ابي_ابي_حدّث_فريندشيب": "twitter.api.Api.UpdateFriendship",
    "تويتير_ابي_ابي_حدّث_يماج": "twitter.api.Api.UpdateImage",
    "تويتير_ابي_ابي_ديستروي_بلوك": "twitter.api.Api.DestroyBlock",
    "تويتير_ابي_ابي_ديستروي_ديريكت_ميساج": "twitter.api.Api.DestroyDirectMessage",
    "تويتير_ابي_ابي_ديستروي_ستاتوس": "twitter.api.Api.DestroyStatus",
    "تويتير_ابي_ابي_ديستروي_سوبسكريبتيون": "twitter.api.Api.DestroySubscription",
    "تويتير_ابي_ابي_ديستروي_فافوريت": "twitter.api.Api.DestroyFavorite",
    "تويتير_ابي_ابي_ديستروي_فريندشيب": "twitter.api.Api.DestroyFriendship",
    "تويتير_ابي_ابي_ديستروي_قائمة": "twitter.api.Api.DestroyList",
    "تويتير_ابي_ابي_ديستروي_ليستس_ميمبير": "twitter.api.Api.DestroyListsMember",
    "تويتير_ابي_ابي_ديستروي_موت": "twitter.api.Api.DestroyMute",
    "تويتير_ابي_ابي_شو_سوبسكريبتيون": "twitter.api.Api.ShowSubscription",
    "تويتير_ابي_ابي_شو_فريندشيب": "twitter.api.Api.ShowFriendship",
    "تويتير_ابي_ابي_ضبط_X_تويتير_هيديرس": "twitter.api.Api.SetXTwitterHeaders",
    "تويتير_ابي_ابي_ضبط_ذاكرة_مؤقتة": "twitter.api.Api.SetCache",
    "تويتير_ابي_ابي_ضبط_ذاكرة_مؤقتة_مهلة": "twitter.api.Api.SetCacheTimeout",
    "تويتير_ابي_ابي_ضبط_ساورك": "twitter.api.Api.SetSource",
    "تويتير_ابي_ابي_ضبط_كريدينتيالس": "twitter.api.Api.SetCredentials",
    "تويتير_ابي_ابي_ضبط_ورليب": "twitter.api.Api.SetUrllib",
    "تويتير_ابي_ابي_ضبط_وسير_اجينت": "twitter.api.Api.SetUserAgent",
    "تويتير_ابي_ابي_فيريفي_كريدينتيالس": "twitter.api.Api.VerifyCredentials",
    "تويتير_ابي_ابي_لوكوب_فريندشيب": "twitter.api.Api.LookupFriendship",
    "تويتير_ابي_ابي_وبلود_ميديا_سيمبل": "twitter.api.Api.UploadMediaSimple",
    "تويتير_ابي_ابي_وبلود_ميديا_مقطّع": "twitter.api.Api.UploadMediaChunked",
    "تويتير_ابي_ابي_وسيرس_لوكوب": "twitter.api.Api.UsersLookup",
    "تويتير_ابي_ابي_ينكومينج_فريندشيب": "twitter.api.Api.IncomingFriendship",
    "تويتير_ابي_ابي_ينيتياليز_معدل_حد": "twitter.api.Api.InitializeRateLimit",
    "تويتير_بارس_تويت_بارس_تويت": "twitter.parse_tweet.ParseTweet",
    "تويتير_بارس_تويت_بارس_تويت_جلب_UR_لس": "twitter.parse_tweet.ParseTweet.getURLs",
    "تويتير_بارس_تويت_بارس_تويت_جلب_اتريبوت_MT": "twitter.parse_tweet.ParseTweet.getAttributeMT",
    "تويتير_بارس_تويت_بارس_تويت_جلب_اتريبوت_RT": "twitter.parse_tweet.ParseTweet.getAttributeRT",
    "تويتير_بارس_تويت_بارس_تويت_جلب_اتريبوت_يموتيكون": "twitter.parse_tweet.ParseTweet.getAttributeEmoticon",
    "تويتير_بارس_تويت_بارس_تويت_جلب_هاشتاجس": "twitter.parse_tweet.ParseTweet.getHashtags",
    "تويتير_بارس_تويت_بارس_تويت_جلب_وسير_هاندليس": "twitter.parse_tweet.ParseTweet.getUserHandles",
    "تويتير_بارس_تويت_يموتيكونس": "twitter.parse_tweet.Emoticons",
    "تويتير_تويتير_وتيلس_بارس_ارج_قائمة": "twitter.twitter_utils.parse_arg_list",
    "تويتير_تويتير_وتيلس_بارس_ميديا_ملف": "twitter.twitter_utils.parse_media_file",
    "تويتير_تويتير_وتيلس_كالك_يكسبيكتيد_ستاتوس_طول": "twitter.twitter_utils.calc_expected_status_length",
    "تويتير_تويتير_وتيلس_هتب_إلى_ملف": "twitter.twitter_utils.http_to_file",
    "تويتير_تويتير_وتيلس_هل_ورل": "twitter.twitter_utils.is_url",
    "تويتير_تويتير_وتيلس_ينف_نوع": "twitter.twitter_utils.enf_type",
    "تويتير_خطأ_بيثون_تويتير_ديبريكاتيون_وارنينج": "twitter.error.PythonTwitterDeprecationWarning",
    "تويتير_خطأ_بيثون_تويتير_ديبريكاتيون_وارنينج_330": "twitter.error.PythonTwitterDeprecationWarning330",
    "تويتير_خطأ_بيثون_تويتير_ديبريكاتيون_وارنينج_340": "twitter.error.PythonTwitterDeprecationWarning340",
    "تويتير_خطأ_تويتير_خطأ": "twitter.error.TwitterError",
    "تويتير_ديبوج_ابي": "twitter.debug.Api",
    "تويتير_ديبوج_ابي_ديبوج_يندبوينت": "twitter.debug.Api.DebugEndpoint",
    "تويتير_راتيليميت_ريساورك_يندبوينت": "twitter.ratelimit.ResourceEndpoint",
    "تويتير_راتيليميت_معدل_حد": "twitter.ratelimit.RateLimit",
    "تويتير_راتيليميت_معدل_حد_جلب_حد": "twitter.ratelimit.RateLimit.get_limit",
    "تويتير_راتيليميت_معدل_حد_ضبط_حد": "twitter.ratelimit.RateLimit.set_limit",
    "تويتير_راتيليميت_معدل_حد_ضبط_ونكنون_حد": "twitter.ratelimit.RateLimit.set_unknown_limit",
    "تويتير_راتيليميت_معدل_حد_ورل_إلى_ريساورك": "twitter.ratelimit.RateLimit.url_to_resource",
    "تويتير_راتيليميت_يندبوينت_معدل_حد": "twitter.ratelimit.EndpointRateLimit",
    "تويتير_موديلس_تريند": "twitter.models.Trend",
    "تويتير_موديلس_تويتير_موديل": "twitter.models.TwitterModel",
    "تويتير_موديلس_تويتير_موديل_اس_جسون_نص": "twitter.models.TwitterModel.AsJsonString",
    "تويتير_موديلس_تويتير_موديل_اس_قاموس": "twitter.models.TwitterModel.AsDict",
    "تويتير_موديلس_تويتير_موديل_جديد_فروم_جسون_قاموس": "twitter.models.TwitterModel.NewFromJsonDict",
    "تويتير_موديلس_ديريكت_ميساج": "twitter.models.DirectMessage",
    "تويتير_موديلس_ستاتوس": "twitter.models.Status",
    "تويتير_موديلس_ستاتوس_جديد_فروم_جسون_قاموس": "twitter.models.Status.NewFromJsonDict",
    "تويتير_موديلس_قائمة": "twitter.models.List",
    "تويتير_موديلس_كاتيجوري": "twitter.models.Category",
    "تويتير_موديلس_ميديا": "twitter.models.Media",
    "تويتير_موديلس_هاشتاج": "twitter.models.Hashtag",
    "تويتير_موديلس_ورل": "twitter.models.Url",
    "تويتير_موديلس_وسير": "twitter.models.User",
    "تويتير_موديلس_وسير_جديد_فروم_جسون_قاموس": "twitter.models.User.NewFromJsonDict",
    "تويتير_موديلس_وسير_ستاتوس": "twitter.models.UserStatus",
}

PYTHON_TWITTER_CONSTS = {
    "تويتير_ابي_ابي_افتراضي_CACHE_مهلة": "twitter.api.Api.DEFAULT_CACHE_TIMEOUT",
    "تويتير_ابي_تشاراكتير_LIMIT": "twitter.api.CHARACTER_LIMIT",
}

IMPORT_MODULES = ['twitter', 'twitter.api', 'twitter.debug', 'twitter.error', 'twitter.models', 'twitter.parse_tweet', 'twitter.ratelimit', 'twitter.twitter_utils']
IMPORT_CHECK = r"(?<![\w.])(?:twitter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_TWITTER_HELP = [
    "# python_twitter - مكتبة twitter للغة APL",
]

_PYTHON_TWITTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_twitter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_TWITTER_CONSTS:
        return PYTHON_TWITTER_CONSTS[word]
    if word in PYTHON_TWITTER_FUNCS:
        return PYTHON_TWITTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_TWITTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_TWITTER_TOKEN.sub(_python_twitter_replace, text)
