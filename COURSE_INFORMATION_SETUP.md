# Course information on results cards

The **Course information** button displays available catalogue fields immediately. It also looks for a closely matching subject article on English Wikipedia. The article is general background and does not establish institution-specific requirements. The panel links to the article and its CC BY-SA licence.

## Configuration

The Wikipedia lookup requires no API key or AI subscription. It does not generate an AI response. The server sends only the course subject to Wikipedia. Student names, grades, index numbers and payment details are excluded.

Set a strong, stable `FLASK_SECRET_KEY` in the hosting environment for signed course requests. Successful references are cached for 30 days and unsuccessful matches for one hour. A shared Redis cache can be used across workers through the existing `REDIS_URL` configuration.

The browser stops waiting after nine seconds and offers a retry. Network access to `en.wikipedia.org` is required for a new reference. A matching article may not exist. Catalogue information remains available when the lookup fails or times out.

The existing chat assistant retains its own provider configuration. The course information feature does not use it.
