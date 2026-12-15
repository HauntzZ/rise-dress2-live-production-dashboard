# System Architecture

## High-level components

1. **Browser UI** — a static HTML, CSS, and vanilla JavaScript application.
2. **Supabase client** — initialized from local runtime configuration in config.js.
3. **Supabase Auth** — authenticates users and reads role metadata for input authorization.
4. **Supabase Database** — stores line configuration and daily production entries.
5. **TV mode** — a read-focused display selected with the mode=tv query parameter.

## Runtime configuration

The application reads window.RISE_CONFIG from config.js. Start by copying config.example.js to config.js and filling in your own Supabase project URL, publishable/anon key, and login email mapping.

## Security notes

- Use only a publishable/anon key in browser code.
- Never expose a service-role key or database password.
- Configure Row Level Security policies for every exposed table.
- Restrict write access to the intended authenticated roles.
- Review authentication and authorization rules before any production deployment.

The exact schema and policies are environment-specific and must be created and validated separately.
