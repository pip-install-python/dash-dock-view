
module DashDockView
using Dash

const resources_path = realpath(joinpath( @__DIR__, "..", "deps"))
const version = "1.0.0"

include("jl/dashdocklayout.jl")
include("jl/dashgridlayout.jl")
include("jl/dashpanelayout.jl")
include("jl/dashsplitlayout.jl")

function __init__()
    DashBase.register_package(
        DashBase.ResourcePkg(
            "dash_dock_view",
            resources_path,
            version = version,
            [
                DashBase.Resource(
    relative_package_path = "dash_dock_view.min.js",
    external_url = "https://unpkg.com/dash_dock_view@1.0.0/dash_dock_view/dash_dock_view.min.js",
    dynamic = nothing,
    async = nothing,
    type = :js
),
DashBase.Resource(
    relative_package_path = "dash_dock_view.min.js.map",
    external_url = "https://unpkg.com/dash_dock_view@1.0.0/dash_dock_view/dash_dock_view.min.js.map",
    dynamic = true,
    async = nothing,
    type = :js
)
            ]
        )

    )
end
end
