import { ActionForm, Field } from '../components/ui'

export function Login({ login }: { login: (email: string, password: string) => Promise<void> }) {
  return (
    <main className="grid min-h-dvh md:grid-cols-[2fr_3fr]">
      <div className="flex items-end bg-cover p-6 text-white md:border-r-8 md:border-cover-deep md:p-10">
        <div className="space-y-2">
          <p className="text-4xl font-bold">SyncRoll</p>
          <p className="max-w-sm text-lg">
            The attendance register that keeps working when the internet or the ERP does not.
          </p>
        </div>
      </div>
      <div className="space-y-5 p-6 md:self-center md:p-16">
        <h1>Log in</h1>
        <ActionForm button="Log in" keepValues onSubmit={({ email, password }) => login(email, password)}>
          <Field label="Email">
            <input name="email" type="email" autoComplete="username" required className="field" />
          </Field>
          <Field label="Password">
            <input name="password" type="password" autoComplete="current-password" required className="field" />
          </Field>
        </ActionForm>
        <p className="text-pencil">No account? Ask your college administrator to create one.</p>
      </div>
    </main>
  )
}
