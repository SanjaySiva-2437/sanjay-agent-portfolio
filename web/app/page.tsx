import { ApiStatus } from "@/components/ApiStatus";

const CLASSIC_SITE = "https://sanjay-portfolio-rust.vercel.app/";

export default function Home() {
  return (
    <main className="mx-auto flex min-h-dvh max-w-4xl flex-col items-center justify-center px-6 text-center">
      <h1 className="text-5xl font-semibold tracking-tight text-balance sm:text-7xl">
        A portfolio run by AI agents.
      </h1>
      <p className="mt-6 text-xl text-muted">Sanjay is building it now.</p>
      <a
        href={CLASSIC_SITE}
        className="mt-10 rounded-full bg-ink px-6 py-3 text-page transition-opacity hover:opacity-80"
      >
        See the classic version
      </a>
      <ApiStatus />
    </main>
  );
}
